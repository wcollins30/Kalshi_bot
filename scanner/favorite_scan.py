"""Stage B: favorite-bias test on one shard of the top series.
For up to M recent settled markets per series: hourly candles for the last 50h -> favorites (70-98c ask,
spread <= 5c) at 24h / 6h / 1h before close. Writes scanner/out/fav_<shard>.csv (one row per bet)."""
import argparse, csv, datetime as dt, os, random, sys, time
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "..", "backtest")); sys.path.insert(0, os.path.join(H, "..", "gas"))
import weather_backtest as wb
HOURS, MAX_GAP, LO, HI = (24, 6, 1), 0.05, 0.70, 0.98
from collect import hourly_candles

def main(shard, nshards, per_series, days, top_file="top.txt", skip_days=0, tag=""):
    top = [l.strip() for l in open(os.path.join(H, "out", top_file)) if l.strip()]
    mine = [s for i, s in enumerate(top) if i % nshards == shard]
    until_dt = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=skip_days)
    since = int((until_dt - dt.timedelta(days=days)).timestamp()); until = int(until_dt.timestamp())
    bets, t0 = [], time.time()
    for s in mine:
        ms = []
        def _in(m):
            try: c = int(dt.datetime.fromisoformat(m["close_time"].replace("Z", "+00:00")).timestamp())
            except Exception: return False
            return since <= c <= until and m.get("result") in ("yes", "no")
        for path in ("/markets", "/historical/markets"):
            cursor = None
            for _ in range(30):
                params = {"series_ticker": s, "min_close_ts": since, "max_close_ts": until, "limit": 1000}
                if path == "/markets": params["status"] = "settled"
                if cursor: params["cursor"] = cursor
                res = wb.kalshi(path, params)
                if not res or "__error__" in res: break
                ms += [m for m in res.get("markets", []) if _in(m)]
                cursor = res.get("cursor")
                if not cursor or len(ms) >= per_series * 3: break
            if len(ms) >= per_series * 3: break
        seen = set(); ms = [m for m in ms if not (m["ticker"] in seen or seen.add(m["ticker"]))]
        def _ct(m):
            try: return int(dt.datetime.fromisoformat(m["close_time"].replace("Z", "+00:00")).timestamp())
            except Exception: return 0
        ms = [m for m in ms if since <= _ct(m) <= until]
        random.Random(5).shuffle(ms)
        n = 0
        for m in ms[:per_series]:
            try:
                c = int(dt.datetime.fromisoformat(m["close_time"].replace("Z", "+00:00")).timestamp())
                o = int(dt.datetime.fromisoformat(m["open_time"].replace("Z", "+00:00")).timestamp())
            except Exception:
                continue
            cs = hourly_candles(s, m["ticker"], max(o, c - 50 * 3600), c + 3600) or []
            n += 1; time.sleep(0.03)
            # when was the outcome effectively known? first hour from which the mid stayed >=97c or <=3c to the end
            mids = [(x[0], (x[1] + x[2]) / 2) for x in cs if x[0] and x[1] is not None and x[2] is not None]
            decided = None
            for k in range(len(mids)):
                if all(v >= 0.97 for _, v in mids[k:]) or all(v <= 0.03 for _, v in mids[k:]):
                    decided = mids[k][0]; break
            exp = m.get("expected_expiration_time") or ""
            for hrs in HOURS:
                ts = c - hrs * 3600
                q = [x for x in cs if x[0] and x[0] <= ts and ts - x[0] <= 7200 and x[1] is not None and x[2] is not None]
                if not q: continue
                _, bid, ask, _, hvol = q[-1]
                if ask - bid > MAX_GAP: continue
                for side, price, won in (("YES", ask, m["result"] == "yes"), ("NO", round(1 - bid, 4), m["result"] == "no")):
                    if LO <= price <= HI:
                        k = max(int(10 // price), 1); fee = wb.taker_fee(k, price, 0.07)
                        bets.append(dict(series=s, event=m.get("event_ticker"), ticker=m["ticker"], close=c, hrs=hrs, side=side,
                                         price=price, won=int(won), fee=fee, contracts=k,
                                         pnl=round(k * ((1 - price) if won else -price) - fee, 4), cost=round(k * price + fee, 4),
                                         ts=ts, decided=decided or '', after_decided=int(bool(decided and ts >= decided)), expected_exp=exp, gap=round(ask - bid, 4), hour_volume=hvol))
        print(f"  {s}: {len(ms)} settled, {n} sampled, {(time.time()-t0)/60:.0f} min", flush=True)
    with open(os.path.join(H, "out", f"fav{tag}_{shard}.csv"), "w", newline="") as fh:
        if bets:
            w = csv.DictWriter(fh, fieldnames=list(bets[0])); w.writeheader(); w.writerows(bets)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", type=int, default=0); ap.add_argument("--nshards", type=int, default=1)
    ap.add_argument("--per-series", type=int, default=150); ap.add_argument("--days", type=int, default=90)
    ap.add_argument("--wide", action="store_true", help="hours 48/36/24/12/6/1, prices 50-99c, gaps up to 10c")
    ap.add_argument("--top-file", default="top.txt"); ap.add_argument("--skip-days", type=int, default=0); ap.add_argument("--tag", default="")
    a = ap.parse_args()
    if a.wide: HOURS, MAX_GAP, LO, HI = (48, 36, 24, 12, 6, 1), 0.10, 0.50, 0.99
    main(a.shard, a.nshards, a.per_series, a.days, a.top_file, a.skip_days, a.tag)
