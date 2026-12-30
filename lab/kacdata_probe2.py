"""Follow-up to kacdata_check.py (which did NOT pass: crossed books). Explains, doesn't re-judge. At most 8 more free downloads. Match rates only, no raw data.
Finds the football and basketball games whose rebuilt book went wrong, when, and whether their ticker file has it right."""
import io, os, random, sys, datetime as dt, bisect
import pandas as pd, pyarrow as pa, pyarrow.compute as pc, pyarrow.parquet as pq
import kacdata_check as K
T = K.T; key = os.environ["KACDATA_KEY"].strip(); utc = dt.timezone.utc; K.MOST = 8
def grab(kind, d, tk):
    if K.used >= K.MOST: sys.exit("Download cap reached.")
    st, b = K.get(f"{kind}/{d:%Y/%m/%d}/{tk}.parquet", key); print(f"  {kind}: status {st}", flush=True) if st != 200 else None
    return pq.read_table(io.BytesIO(b)) if st == 200 else None
def line(name, got, C):
    p = [(got[c[0]], c) for c in C if got.get(c[0])]; off = [max(abs(g[0] - c[1]), abs(g[1] - c[2])) for g, c in p]
    print(f"  {name}: {len(p)}/{len(C)} minutes judged, exact {sum(o < .0011 for o in off)}, within 1c {sum(o < .0101 for o in off)}, crossed {sum(g[0] >= g[1] for g, _ in p)}", flush=True); return p
st, b = K.get("markets.parquet"); cat = pd.read_parquet(io.BytesIO(b))
print("== games that went wrong"); cat["end"] = [min(x) for x in zip(*((pd.to_datetime(cat[c], utc=True) - pd.Timestamp(0, tz="UTC")).dt.total_seconds().fillna(9e9) for c in ("record_end", "market_end")))]
K.KINDS = {k: K.KINDS[k] for k in ("KXNFLGAME", "KXNBAGAME")}
SEEN = {"KXNFLGAME-26DEC06JACCHI-CHI", "KXNBAGAME-26NOV09DENHOU-HOU"}; hm = lambda t: dt.datetime.fromtimestamp(t, utc).strftime("%H:%M")
for lab, tk, d, C in sorted(K.pick(cat), key=lambda p: p[0] != "NFL games"):
    if tk in SEEN: continue
    if K.used + 2 > K.MOST: break
    print(lab, tk, d); t = grab("l2", d, tk)
    if t is None: continue
    got, snaps, gap = K.rebuild(t, [x[0] for x in C]); p = line("order book", got, C); wrong = [x[0] for g, x in p if max(abs(g[0] - x[1]), abs(g[1] - x[2])) > .0011]; cross = {x[0] for g, x in p if g[0] >= g[1]}
    print(f"    {t.num_rows:,} messages, {snaps} mid-day snapshots, longest silence {gap:.0f}s")
    if len(wrong) < 5: continue
    runs = []
    for m in wrong:
        if runs and m - runs[-1][1] <= 60: runs[-1][1] = m
        else: runs.append([m, m])
    print("    wrong stretches (UTC start, minutes):", [(hm(a), int((z - a) / 60) + 1) for a, z in runs][:12]); print(f"    wrong minutes that are also crossed: {len(cross & set(wrong))}/{len(wrong)}; crossed but right: {len(cross - set(wrong))}")
    ev, loc = t.column("event_type").to_pylist(), K.secs(t.column("local_timestamp")); print("    full snapshots at:", [hm(loc[i]) for i in range(1, len(ev) - 1) if ev[i] == "orderbook_snapshot"][:12])
    n = [i for i in range(2, len(ev) - 1) if runs[0][0] - 120 <= loc[i] <= runs[0][0]]; print("    longest pause in the 2 minutes before it went wrong:", round(max([loc[i] - loc[i - 1] for i in n] or [0]), 1), "s")
    q = grab("ticker", d, tk)
    if q is not None:
        ts = K.secs(q.column("timestamp")); y, a = (pc.cast(q.column(k), pa.float64()).to_pylist() for k in ("yes_bid", "yes_ask")); o = sorted(range(len(ts)), key=lambda i: ts[i]); S = [ts[i] for i in o]
        line("ticker file", {x[0]: (y[o[i]], a[o[i]]) for x in C if (i := bisect.bisect_right(S, x[0]) - 1) >= 0}, C)
print("Downloads used this time:", K.used)
