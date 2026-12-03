"""Favorite-bias check on every other gas market type (state change dailies, weekly, monthly, yearly). Paper only.
Buy the favorite side at the ask, N hours before close, only if bid-ask spread <= 5c. $10/bet, taker fee.
Day-bootstrap: bets that close on the same day are resampled together."""
import collections, csv, glob, gzip, os, random, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "backtest"))
import weather_backtest as wb

def group(s):
    if s.startswith("KXAAAGASCD"): return "state daily change"
    if s.startswith("KXAAAGASW"): return "weekly"
    if s in ("KXAAAGASM", "KXAAAGASMINM", "KXAAAGASMAXM") or s.startswith("KXAAAGASM") and len(s) == 11: return "monthly"
    return "yearly/other"

mk = {}
for f in glob.glob(os.path.join(H, "results", "raw2", "quotes_*.csv.gz")):
    with gzip.open(f, "rt") as fh:
        for r in csv.DictReader(fh):
            if not r["end_ts"] or not r["bid"] or not r["ask"]: continue
            m = mk.setdefault(r["ticker"], dict(series=r["series"], result=r["result"], close=int(r["close_ts"]), rows=[]))
            m["rows"].append((int(r["end_ts"]), float(r["bid"]), float(r["ask"])))
for m in mk.values(): m["rows"].sort()
print(f"markets with quotes: {len(mk)}; by type: {dict(collections.Counter(group(m['series']) for m in mk.values()))}\n")

def bets(hrs, lo, hi, grp):
    out = []
    for tk, m in mk.items():
        if group(m["series"]) != grp: continue
        ts = m["close"] - hrs * 3600
        c = [r for r in m["rows"] if r[0] <= ts and ts - r[0] <= 7200]
        if not c: continue
        _, bid, ask = c[-1]
        if ask - bid > 0.05: continue
        for price, won in ((ask, m["result"] == "yes"), (round(1 - bid, 4), m["result"] == "no")):
            if lo <= price <= hi:
                n = max(int(10 // price), 1); fee = wb.taker_fee(n, price, 0.07)
                out.append(dict(be=price + fee / n, day=(m["close"] - 4 * 3600) // 86400, won=won, price=price,
                                pnl=n * ((1 - price) if won else -price) - fee, cost=n * price + fee))
    return out

print("| Type | Hours before close | Favorites | Bets | Days | Win | Break-even | Return | Chance it's a loser |")
print("|---|---|---|---|---|---|---|---|---|")
for grp in ("state daily change", "weekly", "monthly", "yearly/other"):
    for hrs in (48, 24, 12, 6, 3, 1):
        for lo, hi in ((0.70, 0.98), (0.90, 0.98)):
            xs = bets(hrs, lo, hi, grp)
            if len(xs) < 30: continue
            byd = collections.defaultdict(float)
            for x in xs: byd[x["day"]] += x["pnl"]
            d = list(byd.values()); random.seed(1)
            bs = [sum(random.choice(d) for _ in d) for _ in range(2000)]
            wr = sum(x["won"] for x in xs) / len(xs)
            be = sum(x["be"] for x in xs) / len(xs)
            pnl = sum(x["pnl"] for x in xs); cost = sum(x["cost"] for x in xs)
            print(f"| {grp} | {hrs} | {lo*100:.0f}-{hi*100:.0f}c | {len(xs)} | {len(d)} | {wr:.1%} | ~{be:.1%} | {pnl/cost*100:+.1f}% | {sum(b<0 for b in bs)/20:.0f}% |")
