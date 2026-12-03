"""Confirm the promising categories: older windows, setting sensitivity, real trading, month-by-month."""
import collections, csv, glob, os, random
H = os.path.dirname(os.path.abspath(__file__))
GROUPS = {"Gas daily": ["KXAAAGASD"], "Gas weekly": ["KXAAAGASW"], "Rain": ["KXRAIN"], "TSA weekly": ["KXTSAW"], "TSA daily": ["KXTSAD"],
          "Diesel": ["KXDIESELD"], "Trump approval": ["KXTRUMPAPPROVE"], "House races": ["KXHOUSERACE", "KXHOUSEWINSTATE"]}
seen = {}
for r in csv.DictReader(open(os.path.join(H, "out", "series_all.csv"))): seen.setdefault(r["series"], r)
def group(s):
    for g, ss in GROUPS.items():
        if s in ss: return g
    c = seen.get(s, {}).get("category", "")
    return "Politics/elections (other)" if c in ("Politics", "Elections") else ("Entertainment" if c == "Entertainment" else "Other")

B = []
for f in glob.glob(os.path.join(H, "out", "fav_conf*_*.csv")):
    win = int(os.path.basename(f).split("_")[1].replace("conf", ""))
    for b in csv.DictReader(open(f)):
        if b.get("after_decided") == "1": continue
        b["win"] = win; b["g"] = group(b["series"])
        for k in ("close", "hrs", "won", "contracts"): b[k] = int(float(b[k]))
        for k in ("price", "fee", "pnl", "cost", "gap"): b[k] = float(b[k] or 0)
        b["vol"] = float(b.get("hour_volume") or 0); b["day"] = (b["close"] - 4 * 3600) // 86400
        b["be"] = b["price"] + b["fee"] / b["contracts"]; b["month"] = __import__("datetime").datetime.utcfromtimestamp(b["close"]).strftime("%Y-%m")
        B.append(b)

def st(xs, boot=True):
    if len(xs) < 15: return None
    byd = collections.defaultdict(float)
    for x in xs: byd[x["day"]] += x["pnl"]
    d = list(byd.values()); lose = None
    if boot:
        random.seed(4); bs = [sum(random.choice(d) for _ in d) for _ in range(1000)]; lose = sum(b < 0 for b in bs) / 1000
    return dict(n=len(xs), won=sum(x["won"] for x in xs) / len(xs), be=sum(x["be"] for x in xs) / len(xs),
                ret=sum(x["pnl"] for x in xs) / sum(x["cost"] for x in xs), lose=lose)
f = lambda s: "–" if not s else f"{s['ret']:+.1%} ({s['n']})"
base = lambda x: 0.70 <= x["price"] <= 0.98 and x["gap"] <= 0.05
out = ["# Confirmation run", "", "Base rule: favorite 70-98c, gap <= 5c. Cells: return (bets). Windows are 90 days each, newest first.", ""]
wins = sorted({b["win"] for b in B})
names = [f"{w}-{w + 90}d ago" for w in wins]
out += ["## 1. Older windows (24 hours before close)", "", "| Category | " + " | ".join(names) + " | All |", "|---|" + "---|" * (len(wins) + 1)]
for g in list(GROUPS) + ["Politics/elections (other)", "Entertainment"]:
    xs = [b for b in B if b["g"] == g and base(b) and b["hrs"] == 24]
    out.append(f"| {g} | " + " | ".join(f(st([x for x in xs if x["win"] == w], False)) for w in wins) + f" | {f(st(xs, False))} |")
out += ["", "## 2. Sensitivity (all windows pooled)", "", "| Category | 48h | 36h | 24h | 12h | 6h | 1h | 80-95c @24h | gap<=3c @24h | gap<=8c @24h | traded that hour @24h |", "|---|---|---|---|---|---|---|---|---|---|---|"]
for g in list(GROUPS) + ["Politics/elections (other)", "Entertainment"]:
    xs = [b for b in B if b["g"] == g]
    cells = [f(st([x for x in xs if base(x) and x["hrs"] == h], False)) for h in (48, 36, 24, 12, 6, 1)]
    cells += [f(st([x for x in xs if 0.80 <= x["price"] <= 0.95 and x["gap"] <= 0.05 and x["hrs"] == 24], False)),
              f(st([x for x in xs if 0.70 <= x["price"] <= 0.98 and x["gap"] <= 0.03 and x["hrs"] == 24], False)),
              f(st([x for x in xs if 0.70 <= x["price"] <= 0.98 and x["gap"] <= 0.08 and x["hrs"] == 24], False)),
              f(st([x for x in xs if base(x) and x["hrs"] == 24 and x["vol"] > 0], False))]
    out.append(f"| {g} | " + " | ".join(cells) + " |")
out += ["", "## 3. Month by month (base rule, 24h) and luck check", ""]
for g in list(GROUPS) + ["Politics/elections (other)", "Entertainment"]:
    xs = sorted([b for b in B if b["g"] == g and base(b) and b["hrs"] == 24], key=lambda x: x["close"])
    s = st(xs)
    if not s: continue
    mo = collections.defaultdict(list)
    for x in xs: mo[x["month"]].append(x)
    pos = sum(sum(y["pnl"] for y in v) > 0 for v in mo.values())
    streak = worst = 0
    for x in xs:
        streak = streak + 1 if not x["won"] else 0; worst = max(worst, streak)
    out.append(f"- **{g}**: {s['n']} bets, won {s['won']:.1%} vs {s['be']:.1%} needed, {s['ret']:+.1%}; chance it's a loser {s['lose']:.0%}; "
               f"profitable months {pos} of {len(mo)}; longest losing streak {worst}")
open(os.path.join(H, "out", "confirm_report.md"), "w").write("\n".join(out) + "\n"); print("\n".join(out))
