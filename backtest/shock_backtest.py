"""Do Kalshi markets overreact to news shocks? (the "Jensen at 2c" pattern, tested on history)

For settled markets in news categories (politics, elections, world, companies, economics, tech, health):
hourly prices over the last 30 days of each market. A "shock" = the mid price moved 25+ points within 24 hours,
at least 24 hours before close, and the market wasn't already decided (mid 3-97c after the move).
For the first shock in each market, one hour later we paper-buy $10 of:
  FADE   = the side that just lost value (bet the move was too big)
  FOLLOW = the side that just gained (bet the move continues)
held to settlement, at the real ask, after fees. Also: how far the price came back 24h and 72h later.
Usage: python backtest/shock_backtest.py SHARD NSHARDS -> scanner/out/shocks_SHARD.csv
       python backtest/shock_backtest.py report        -> scanner/out/shock_report.md"""
import bisect, csv, datetime as dt, glob, os, sys, time
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, "..")
sys.path.insert(0, H); sys.path.insert(0, os.path.join(ROOT, "gas"))
import weather_backtest as wb
from collect import hourly_candles

CATS = {"Politics", "Elections", "World", "Companies", "Economics", "Science and Technology", "Health", "Social"}
N_SERIES, PER_SERIES, SHOCK, OUT = 360, 50, 0.25, os.path.join(ROOT, "scanner", "out")


def num(v):
    try: return float(v)
    except (TypeError, ValueError): return 0.0


def series_list():
    seen = {}
    for r in csv.DictReader(open(os.path.join(OUT, "series_all.csv"))):
        if r["category"] in CATS and r.get("frequency") not in ("fifteen_min", "hourly", "daily"): seen.setdefault(r["series"], r)
    return sorted(seen.values(), key=lambda r: -num(r["volume"]))[:N_SERIES]


def collect(shard, nshards):
    since = int((dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=540)).timestamp())
    mine = [r for i, r in enumerate(series_list()) if i % nshards == shard]
    rows, t0 = [], time.time()
    for r in mine:
        s = r["series"]
        ms = [m for m in wb.list_settled_markets(s, {"min_close_ts": since}) if m.get("result") in ("yes", "no")]
        ms.sort(key=lambda m: -num(wb.pick(m, "volume_fp", "volume")))
        for m in ms[:PER_SERIES]:
            try:
                c = int(dt.datetime.fromisoformat(m["close_time"].replace("Z", "+00:00")).timestamp())
                o = int(dt.datetime.fromisoformat(m["open_time"].replace("Z", "+00:00")).timestamp())
            except Exception: continue
            if c < since or c - o < 3 * 86400: continue
            cs = hourly_candles(s, m["ticker"], max(o, c - 30 * 86400), c) or []; time.sleep(0.03)
            pts = {x[0]: x for x in cs if x[0] and x[1] is not None and x[2] is not None and x[2] - x[1] <= 0.10}
            if len(pts) < 48: continue
            ts = sorted(pts); mid = {t: (pts[t][1] + pts[t][2]) / 2 for t in ts}
            for i, t in enumerate(ts):
                if c - t < 24 * 3600: break
                j = bisect.bisect_left(ts, t - 26 * 3600)
                if j >= len(ts) or ts[j] > t - 22 * 3600: continue
                prev = [ts[j]]
                mv = mid[t] - mid[prev[0]]
                if abs(mv) < SHOCK or not 0.03 <= mid[t] <= 0.97: continue
                if i + 1 >= len(ts) or ts[i + 1] > t + 3 * 3600: break
                nxt = [ts[i + 1]]
                bid, ask = pts[nxt[0]][1], pts[nxt[0]][2]
                def later(h):
                    k = bisect.bisect_left(ts, t + h * 3600)
                    return mid[ts[k]] if k < len(ts) else ""
                rows.append(dict(series=s, category=r["category"], ticker=m["ticker"], title=(m.get("title") or "")[:90], result=m["result"],
                                 shock_ts=t, hours_to_close=round((c - t) / 3600), before=round(mid[prev[0]], 3), after=round(mid[t], 3),
                                 move=round(mv, 3), entry_bid=bid, entry_ask=ask, mid_24h=later(24), mid_72h=later(72)))
                break
        print(f"  {s}: {len(ms)} settled, rows {len(rows)}, {(time.time() - t0) / 60:.0f} min", flush=True)
    with open(os.path.join(OUT, f"shocks_{shard}.csv"), "w", newline="") as fh:
        if rows:
            w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)


def report():
    import numpy as np, pandas as pd
    d = pd.concat([pd.read_csv(f) for f in glob.glob(os.path.join(OUT, "shocks_*.csv")) if os.path.getsize(f) > 10]).drop_duplicates("ticker").reset_index(drop=True)
    def trade(r, kind):
        fell = r.move < 0
        buy_yes = fell if kind == "fade" else not fell
        price = r.entry_ask if buy_yes else round(1 - r.entry_bid, 4)
        if not 0.01 <= price <= 0.99: return pd.Series(dict(price=np.nan, won=np.nan, cost=np.nan, pnl=np.nan))
        k = max(int(10 // price), 1); fee = wb.taker_fee(k, price, 0.07); won = (r.result == "yes") == buy_yes
        return pd.Series(dict(price=price, won=int(won), cost=k * price + fee, pnl=k * ((1 - price) if won else -price) - fee))
    def summ(x):
        x = x.dropna(subset=["pnl"])
        if not len(x): return "0 bets"
        rng = np.random.default_rng(1); p = x.pnl.to_numpy()
        luck = (p[rng.integers(0, len(p), (4000, len(p)))].sum(1) < 0).mean() * 100
        return f"{len(x)} bets, won {x.won.mean() * 100:.0f}%, avg price {x.price.mean() * 100:.0f}c, return {x.pnl.sum() / x.cost.sum() * 100:+.1f}%, chance it's a loser {luck:.0f}%"
    F = d.join(d.apply(trade, axis=1, kind="fade")); G = d.join(d.apply(trade, axis=1, kind="follow"))
    F["size"] = pd.cut(d.move.abs(), [0.25, 0.35, 0.5, 1.0]); F["band"] = pd.cut(F.price, [0, 0.1, 0.25, 0.5, 0.75, 1])
    rev = lambda col: (pd.to_numeric(d[col], errors="coerce") - d.after) * -np.sign(d.move)
    d["back24"] = rev("mid_24h"); d["back72"] = rev("mid_72h")
    L = ["# Do Kalshi markets overreact to news shocks? (backtest)", "",
         f"{len(d)} shocks (25+ point move in 24h, 24h+ before close, not yet decided) in {d.series.nunique()} news series. "
         "Bet placed one hour after the shock at the real ask, $10, held to settlement, after fees.", "",
         "| Strategy | Result |", "|---|---|", f"| FADE the move | {summ(F)} |", f"| FOLLOW the move | {summ(G)} |", "",
         f"Price 24h later came back toward where it started by {d.back24.mean() * 100:+.1f} points on average "
         f"({(d.back24 > 0).mean() * 100:.0f}% of shocks moved back); 72h later {d.back72.mean() * 100:+.1f} points.", "",
         "## Fade, by size of the move", "", "| Move | Result |", "|---|---|"]
    for k, x in F.groupby("size", observed=True): L.append(f"| {k} | {summ(x)} |")
    L += ["", "## Fade, by the price we'd pay (cheap = longshot, like Jensen at 2c)", "", "| Price | Result |", "|---|---|"]
    for k, x in F.groupby("band", observed=True): L.append(f"| {k} | {summ(x)} |")
    L += ["", "## Fade vs follow, by category", "", "| Category | Fade | Follow |", "|---|---|---|"]
    for k in sorted(d.category.unique()): L.append(f"| {k} | {summ(F[F.category == k])} | {summ(G[G.category == k])} |")
    L += ["", "## Fade, by time left when the shock hit", "", "| Time to close | Result |", "|---|---|"]
    F["left"] = pd.cut(d.hours_to_close, [0, 72, 24 * 7, 24 * 30, 10 ** 6], labels=["1-3 days", "3-7 days", "1-4 weeks", "4+ weeks"])
    for k, x in F.groupby("left", observed=True): L.append(f"| {k} | {summ(x)} |")
    L += ["", "Read with care: one bet per market (its first shock); markets sampled by volume (top 50 per series), last ~18 months."]
    open(os.path.join(OUT, "shock_report.md"), "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    report() if sys.argv[1] == "report" else collect(int(sys.argv[1]), int(sys.argv[2]))
