"""Stage C: favorite-bias report across the scanned series (run locally on scanner/out)."""
import collections, csv, glob, os, random
H = os.path.dirname(os.path.abspath(__file__))
meta = {r["series"]: r for r in csv.DictReader(open(os.path.join(H, "out", "series_all.csv")))}
bets = [r for f in sorted(glob.glob(os.path.join(H, "out", "fav_*.csv"))) for r in csv.DictReader(open(f))]
for b in bets:
    for k in ("close", "hrs", "won"): b[k] = int(b[k])
    for k in ("price", "fee", "pnl", "cost"): b[k] = float(b[k])
    b["contracts"] = int(b["contracts"]); b["day"] = (b["close"] - 4 * 3600) // 86400
    b["be"] = b["price"] + b["fee"] / b["contracts"]

def stats(xs, boot=True):
    n = len(xs); w = sum(x["won"] for x in xs) / n; be = sum(x["be"] for x in xs) / n
    pnl = sum(x["pnl"] for x in xs); cost = sum(x["cost"] for x in xs)
    lose = None
    if boot:
        byd = collections.defaultdict(float)
        for x in xs: byd[x["day"]] += x["pnl"]
        d = list(byd.values()); random.seed(2)
        bs = [sum(random.choice(d) for _ in d) for _ in range(1000)]
        lose = sum(b < 0 for b in bs) / 10
    return n, w, be, pnl / cost * 100, lose

out = [f"# Kalshi-wide favorite-bias scan", "",
       f"{len(bets)} bets on {len({b['series'] for b in bets})} series (last 90 days, up to 150 markets each). "
       "Favorite = side with ask 70-98c, buy-sell gap <= 5c, at 24h / 6h / 1h before close; $10, taker fee.", "",
       "## By category (all three timings pooled)", "",
       "| Category | Series | Bets | Won | Break-even | Return | Chance it's a loser |", "|---|---|---|---|---|---|---|"]
cats = collections.defaultdict(list)
for b in bets: cats[meta.get(b["series"], {}).get("category", "?")].append(b)
for c, xs in sorted(cats.items(), key=lambda kv: -len(kv[1])):
    n, w, be, r, l = stats(xs)
    out.append(f"| {c} | {len({x['series'] for x in xs})} | {n} | {w:.1%} | {be:.1%} | {r:+.1f}% | {l:.0f}% |")
out += ["", "## By timing (all series)", "", "| Hours before close | Bets | Won | Break-even | Return |", "|---|---|---|---|---|"]
for h in (24, 6, 1):
    n, w, be, r, _ = stats([b for b in bets if b["hrs"] == h], boot=False)
    out.append(f"| {h} | {n} | {w:.1%} | {be:.1%} | {r:+.1f}% |")
out += ["", "## Series that pass (>= 60 bets; positive in BOTH halves; chance it's a loser <= 10%)", "",
        "| Series | Title | Category | Bets | Won | Break-even | Return | 1st half | 2nd half | Chance loser |",
        "|---|---|---|---|---|---|---|---|---|---|"]
per = collections.defaultdict(list)
for b in bets: per[b["series"]].append(b)
rows = []
for s, xs in per.items():
    if len(xs) < 60: continue
    xs.sort(key=lambda x: x["close"]); h = len(xs) // 2
    n, w, be, r, l = stats(xs)
    r1 = stats(xs[:h], False)[3]; r2 = stats(xs[h:], False)[3]
    rows.append((s, n, w, be, r, r1, r2, l))
passed = [x for x in rows if x[5] > 0 and x[6] > 0 and x[7] <= 10]
for s, n, w, be, r, r1, r2, l in sorted(passed, key=lambda x: -x[4]):
    m = meta.get(s, {})
    out.append(f"| {s} | {m.get('title','')[:40]} | {m.get('category','')} | {n} | {w:.1%} | {be:.1%} | {r:+.1f}% | {r1:+.1f}% | {r2:+.1f}% | {l:.0f}% |")
out += ["", f"{len(passed)} of {len(rows)} series with >= 60 bets pass. By chance alone, expect roughly {round(len(rows) * 0.05)}-{round(len(rows) * 0.1)} to pass.", "",
        "## Worst series (most negative, >= 60 bets)", "", "| Series | Title | Bets | Return |", "|---|---|---|---|"]
for s, n, w, be, r, r1, r2, l in sorted(rows, key=lambda x: x[4])[:10]:
    out.append(f"| {s} | {meta.get(s, {}).get('title','')[:40]} | {n} | {r:+.1f}% |")
open(os.path.join(H, "out", "report.md"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
