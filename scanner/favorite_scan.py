"""Stage B: favorite-bias test on one shard of the top series.
For up to M recent settled markets per series: hourly candles for the last 50h -> favorites (70-98c ask,
spread <= 5c) at 24h / 6h / 1h before close. Writes scanner/out/fav_<shard>.csv (one row per bet)."""
import argparse, csv, datetime as dt, os, random, sys, time
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "..", "backtest")); sys.path.insert(0, os.path.join(H, "..", "gas"))
import weather_backtest as wb
from collect import hourly_candles

def main(shard, nshards, per_series, days):
    top = [l.strip() for l in open(os.path.join(H, "out", "top.txt")) if l.strip()]
    mine = [s for i, s in enumerate(top) if i % nshards == shard]
    since = int((dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)).timestamp())
    bets, t0 = [], time.time()
    for s in mine:
        res = wb.kalshi("/markets", {"series_ticker": s, "status": "settled", "min_close_ts": since, "limit": 1000})
        ms = [m for m in ((res or {}).get("markets", []) if res and "__error__" not in res else []) if m.get("result") in ("yes", "no")]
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
            for hrs in (24, 6, 1):
                ts = c - hrs * 3600
                q = [x for x in cs if x[0] and x[0] <= ts and ts - x[0] <= 7200 and x[1] is not None and x[2] is not None]
                if not q: continue
                _, bid, ask, _, _ = q[-1]
                if ask - bid > 0.05: continue
                for side, price, won in (("YES", ask, m["result"] == "yes"), ("NO", round(1 - bid, 4), m["result"] == "no")):
                    if 0.70 <= price <= 0.98:
                        k = max(int(10 // price), 1); fee = wb.taker_fee(k, price, 0.07)
                        bets.append(dict(series=s, event=m.get("event_ticker"), ticker=m["ticker"], close=c, hrs=hrs, side=side,
                                         price=price, won=int(won), fee=fee, contracts=k,
                                         pnl=round(k * ((1 - price) if won else -price) - fee, 4), cost=round(k * price + fee, 4)))
        print(f"  {s}: {len(ms)} settled, {n} sampled, {(time.time()-t0)/60:.0f} min", flush=True)
    with open(os.path.join(H, "out", f"fav_{shard}.csv"), "w", newline="") as fh:
        if bets:
            w = csv.DictWriter(fh, fieldnames=list(bets[0])); w.writeheader(); w.writerows(bets)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", type=int, default=0); ap.add_argument("--nshards", type=int, default=1)
    ap.add_argument("--per-series", type=int, default=150); ap.add_argument("--days", type=int, default=90)
    a = ap.parse_args(); main(a.shard, a.nshards, a.per_series, a.days)
