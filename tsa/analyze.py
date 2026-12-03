"""TSA markets: (1) how sharp is the market before close, vs a simple same-weekday-last-week model;
(2) does the favorite bias show up (buy 70-98c side, gap <= 5c, $10, taker fee)."""
import collections, csv, datetime as dt, gzip, os, random, statistics as st, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "backtest"))
import weather_backtest as wb
rows = list(csv.DictReader(gzip.open(os.path.join(H, "out", "kalshi_quotes.csv.gz"), "rt")))
tsa = {dt.date.fromisoformat(r["date"]): int(r["travelers"]) for r in csv.DictReader(open(os.path.join(H, "out", "tsa_daily.csv")))}
mk = {}
for r in rows:
    if not r["end_ts"] or r["bid"] in ("", "None") or r["ask"] in ("", "None"): continue
    m = mk.setdefault(r["ticker"], dict(series=r["series"], event=r["event"], strike=float(r["floor"] or 0), res=r["result"], value=r["value"], close=int(r["close_ts"]), q=[]))
    m["q"].append((int(r["end_ts"]), float(r["bid"]), float(r["ask"])))
for m in mk.values(): m["q"].sort()
out = ["# TSA markets", ""]
# (1) sharpness, daily markets: implied 50/50 line at N hours before close vs settled value; model = same weekday last week
ev = collections.defaultdict(list)
for m in mk.values():
    if m["series"] == "KXTSAD": ev[m["event"]].append(m)
out += ["## How close is the market before close (daily markets)", "", "| Hours before close | Events | Market's median miss | Simple model's median miss |", "|---|---|---|---|"]
for hrs in (36, 24, 12, 6, 2):
    miss_m, miss_s = [], []
    for e, ms in ev.items():
        try: val = float(ms[0]["value"].replace(",", ""))
        except Exception: continue
        ts = ms[0]["close"] - hrs * 3600
        pts = []
        for m in ms:
            c = [x for x in m["q"] if x[0] <= ts and ts - x[0] <= 7200]
            if c: pts.append((m["strike"], (c[-1][1] + c[-1][2]) / 2))
        pts.sort(); imp = None
        for (k1, p1), (k2, p2) in zip(pts, pts[1:]):
            if p1 >= .5 >= p2 and p1 != p2: imp = k1 + (p1 - .5) / (p1 - p2) * (k2 - k1); break
        if imp is None: continue
        miss_m.append(abs(imp - val))
        d = wb.event_date(e)
        if d and d - dt.timedelta(days=7) in tsa and d - dt.timedelta(days=364) in tsa and d - dt.timedelta(days=371) in tsa:
            pred = tsa[d - dt.timedelta(days=7)] * tsa[d - dt.timedelta(days=364)] / tsa[d - dt.timedelta(days=371)]
            miss_s.append(abs(pred - val))
    if miss_m:
        out.append(f"| {hrs} | {len(miss_m)} | {st.median(miss_m):,.0f} travelers | {st.median(miss_s):,.0f} travelers |" if miss_s else f"| {hrs} | {len(miss_m)} | {st.median(miss_m):,.0f} | – |")
# (2) favorite bias
def bets(series, hrs):
    xs = []
    for m in mk.values():
        if m["series"] != series: continue
        ts = m["close"] - hrs * 3600
        c = [x for x in m["q"] if x[0] <= ts and ts - x[0] <= 7200]
        if not c: continue
        _, b, a = c[-1]
        if a - b > 0.05: continue
        for side, price, won in (("YES", a, m["res"] == "yes"), ("NO", round(1 - b, 4), m["res"] == "no")):
            if 0.70 <= price <= 0.98:
                n = max(int(10 // price), 1); fee = wb.taker_fee(n, price, 0.07)
                xs.append(dict(day=m["close"] // 86400, won=won, price=price, be=price + fee / n, pnl=n * ((1 - price) if won else -price) - fee, cost=n * price + fee))
    return xs
out += ["", "## Favorite bias (buy the 70-98c side, gap <= 5c, $10/bet)", "", "| Market | Hours before close | Bets | Won | Needed | Return | Chance it's a loser |", "|---|---|---|---|---|---|---|"]
for s in ("KXTSAD", "KXTSAW"):
    for hrs in (48, 24, 6, 1):
        xs = bets(s, hrs)
        if len(xs) < 20: continue
        byd = collections.defaultdict(float)
        for x in xs: byd[x["day"]] += x["pnl"]
        d = list(byd.values()); random.seed(3); bs = [sum(random.choice(d) for _ in d) for _ in range(2000)]
        out.append(f"| {s} | {hrs} | {len(xs)} | {sum(x['won'] for x in xs)/len(xs):.1%} | {sum(x['be'] for x in xs)/len(xs):.1%} | {sum(x['pnl'] for x in xs)/sum(x['cost'] for x in xs)*100:+.1f}% | {sum(b<0 for b in bs)/20:.0f}% |")
open(os.path.join(H, "out", "report.md"), "w").write("\n".join(out) + "\n"); print("\n".join(out))
