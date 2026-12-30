"""Follow-up to kacdata_check.py (which did NOT pass: crossed books). Explains, doesn't re-judge. At most 32 more free downloads. Match rates only, no raw data.
1. The 15-minute coins, which the check mostly skipped. 2. The two busiest football/basketball games: when the rebuilt book goes wrong, and whether their ticker file has it right."""
import io, os, random, sys, datetime as dt, bisect
import pandas as pd, pyarrow as pa, pyarrow.compute as pc, pyarrow.parquet as pq
import kacdata_check as K
T = K.T; key = os.environ["KACDATA_KEY"].strip(); utc = dt.timezone.utc; K.MOST = 32
def grab(kind, d, tk):
    if K.used >= K.MOST: sys.exit("Download cap reached.")
    st, b = K.get(f"{kind}/{d:%Y/%m/%d}/{tk}.parquet", key); print(f"  {kind}: status {st}", flush=True) if st != 200 else None
    return pq.read_table(io.BytesIO(b)) if st == 200 else None
def line(name, got, C):
    p = [(got[c[0]], c) for c in C if got.get(c[0])]; off = [max(abs(g[0] - c[1]), abs(g[1] - c[2])) for g, c in p]
    print(f"  {name}: {len(p)}/{len(C)} minutes judged, exact {sum(o < .0011 for o in off)}, within 1c {sum(o < .0101 for o in off)}, crossed {sum(g[0] >= g[1] for g, _ in p)}", flush=True); return p
st, b = K.get("markets.parquet"); cat = pd.read_parquet(io.BytesIO(b))
for s in ("KXBTC15M", "KXETH15M", "KXSOL15M"):
    print("==", s); c = cat[cat.series == s].sort_values("market_ticker").iloc[len(cat[cat.series == s]) // 2]
    print("  catalog example:", c.market_ticker, "| recorded", c.record_start, "to", c.record_end, "| market", c.market_start, "to", c.market_end)
    ms = []
    for back in (24, 27, 30, 33):
        z = int(dt.datetime.now(utc).timestamp()) - back * 86400; ms += (T.api("/markets", {"series_ticker": s, "min_close_ts": z - 86400, "max_close_ts": z, "status": "settled", "limit": 1000}) or {}).get("markets") or []
    print("  settled markets Kalshi lists:", len(ms)); random.Random(1).shuffle(ms); n = 0
    for m in ms[:20]:
        a, z = T.stamp(m["open_time"]), T.stamp(m["close_time"]); d = dt.datetime.fromtimestamp(z - 480, utc).date(); C = [x for x in T.candles(m, a, z, 1) if x[0] < z]
        if len(C) < 8: continue
        t = grab("l2", d, m["ticker"]); n += 1
        if t is None: continue
        got, snaps, gap = K.rebuild(t, [x[0] for x in C]); line("order book", got, C); print(f"    {t.num_rows:,} messages, {snaps} mid-day snapshots, longest silence {gap:.0f}s")
        tr = grab("trades", d, m["ticker"]); mine = K.all_trades(m["ticker"], K.day0(d), K.day0(d) + 86400)
        if tr is not None and mine: print(f"    trades {len(set(tr.column('trade_id').to_pylist()) & set(mine))}/{len(mine)}")
        if n == 4: break
    print("  tried", n)
print("== busiest games"); cat["end"] = [min(x) for x in zip(*((pd.to_datetime(cat[c], utc=True) - pd.Timestamp(0, tz="UTC")).dt.total_seconds().fillna(9e9) for c in ("record_end", "market_end")))]
K.KINDS = {k: K.KINDS[k] for k in ("KXNFLGAME", "KXNBAGAME")}
class R(random.Random): pass
picks = [p for p in K.pick(cat)]
for lab in ("NFL games", "NBA games"):
    c = [p for p in picks if p[0] == lab]
    if not c: continue
    _, tk, d, C = max(c, key=lambda p: sum(x[3] for x in p[3])); print(lab, tk, d); t = grab("l2", d, tk); q = grab("ticker", d, tk)
    if t is not None:
        got, snaps, gap = K.rebuild(t, [x[0] for x in C]); p = line("order book", got, C); print(f"    {t.num_rows:,} messages, {snaps} mid-day snapshots, longest silence {gap:.0f}s"); bad = [x[0] for g, x in p if g[0] >= g[1]]; runs = []
        for m in bad:
            if runs and m - runs[-1][1] <= 60: runs[-1][1] = m
            else: runs.append([m, m])
        print("    crossed stretches (UTC start, minutes):", [(dt.datetime.fromtimestamp(a, utc).strftime("%H:%M"), int((z - a) / 60) + 1) for a, z in runs][:15])
        ok = [abs(g[0] - x[1]) < .0011 and abs(g[1] - x[2]) < .0011 for g, x in p if g[0] < g[1]]; print(f"    exact when not crossed: {sum(ok)}/{len(ok)}")
    if q is not None:
        ts = K.secs(q.column("timestamp")); y, a = (pc.cast(q.column(n), pa.float64()).to_pylist() for n in ("yes_bid", "yes_ask")); o = sorted(range(len(ts)), key=lambda i: ts[i]); S = [ts[i] for i in o]
        line("ticker file", {x[0]: (y[o[i]], a[o[i]]) for x in C if (i := bisect.bisect_right(S, x[0]) - 1) >= 0}, C)
print("Downloads used this time:", K.used)
