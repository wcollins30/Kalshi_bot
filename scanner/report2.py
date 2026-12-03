"""Round 2: (a) are the 14 sports winners real? (drop bets placed after the outcome was known; re-test on the prior
90 days); (b) favorite bias across 200 non-sports series."""
import collections, csv, glob, os, random
H = os.path.dirname(os.path.abspath(__file__))
seen = {}
for r in csv.DictReader(open(os.path.join(H, "out", "series_all.csv"))): seen.setdefault(r["series"], r)

def load(tag):
    out = []
    for f in sorted(glob.glob(os.path.join(H, "out", f"fav{tag}_*.csv"))):
        for b in csv.DictReader(open(f)):
            for k in ("close", "hrs", "won", "contracts", "after_decided"): b[k] = int(float(b.get(k) or 0))
            for k in ("price", "fee", "pnl", "cost"): b[k] = float(b[k])
            b["day"] = (b["close"] - 4 * 3600) // 86400; b["be"] = b["price"] + b["fee"] / b["contracts"]
            out.append(b)
    return out

def stats(xs):
    if not xs: return None
    n = len(xs); byd = collections.defaultdict(float)
    for x in xs: byd[x["day"]] += x["pnl"]
    d = list(byd.values()); random.seed(2)
    bs = [sum(random.choice(d) for _ in d) for _ in range(1000)]
    return dict(n=n, won=sum(x["won"] for x in xs) / n, be=sum(x["be"] for x in xs) / n,
                ret=sum(x["pnl"] for x in xs) / sum(x["cost"] for x in xs), lose=sum(b < 0 for b in bs) / 1000)

fmt = lambda s: "no bets" if not s else f"{s['n']} bets, won {s['won']:.1%} vs {s['be']:.1%} needed, {s['ret']:+.1%}, chance it's a loser {s['lose']:.0%}"
out = ["# Scanner round 2", ""]
rec, old = load("_s14"), load("_s14old")
out += ["## (a) The 14 sports series that passed round 1", "",
        f"Recent 90 days, all bets: {fmt(stats(rec))}",
        f"Recent 90 days, dropping bets placed after the outcome was effectively known ({sum(b['after_decided'] for b in rec)} dropped): {fmt(stats([b for b in rec if not b['after_decided']]))}",
        f"Prior 90 days (never seen), clean bets: {fmt(stats([b for b in old if not b['after_decided']]))}", "",
        "| Series | Recent, clean | Prior 90 days, clean |", "|---|---|---|"]
for s in sorted({b["series"] for b in rec + old}):
    a = stats([b for b in rec if b["series"] == s and not b["after_decided"]]); o = stats([b for b in old if b["series"] == s and not b["after_decided"]])
    f2 = lambda x: "–" if not x else f"{x['n']} bets, {x['ret']:+.1%}"
    out.append(f"| {s} | {f2(a)} | {f2(o)} |")
out += ["", "By timing (recent + prior, clean):"]
for h in (24, 6, 1):
    out.append(f"- {h}h before close: {fmt(stats([b for b in rec + old if b['hrs'] == h and not b['after_decided']]))}")

ns = [b for b in load("_ns") if not b["after_decided"]]
out += ["", "## (b) Non-sports series (clean bets only)", "", "| Category | Series | Result |", "|---|---|---|"]
cats = collections.defaultdict(list)
for b in ns: cats[seen.get(b["series"], {}).get("category", "?")].append(b)
for c, xs in sorted(cats.items(), key=lambda kv: -len(kv[1])):
    out.append(f"| {c} | {len({x['series'] for x in xs})} | {fmt(stats(xs))} |")
out += ["", "Series passing (>= 60 bets, positive in both halves, chance it's a loser <= 10%):", "",
        "| Series | Title | Bets | Won | Needed | Return | 1st half | 2nd half |", "|---|---|---|---|---|---|---|---|"]
per = collections.defaultdict(list); n_tested = 0; passed = []
for b in ns: per[b["series"]].append(b)
for s, xs in per.items():
    if len(xs) < 60: continue
    n_tested += 1; xs.sort(key=lambda x: x["close"]); h = len(xs) // 2
    a, h1, h2 = stats(xs), stats(xs[:h]), stats(xs[h:])
    if h1["ret"] > 0 and h2["ret"] > 0 and a["lose"] <= .10: passed.append((s, a, h1, h2))
for s, a, h1, h2 in sorted(passed, key=lambda x: -x[1]["ret"]):
    out.append(f"| {s} | {seen.get(s, {}).get('title', '')[:38]} | {a['n']} | {a['won']:.1%} | {a['be']:.1%} | {a['ret']:+.1%} | {h1['ret']:+.1%} | {h2['ret']:+.1%} |")
out += ["", f"{len(passed)} of {n_tested} series pass; by chance expect about {round(n_tested * .05)}-{round(n_tested * .1)}."]
open(os.path.join(H, "out", "report2.md"), "w").write("\n".join(out) + "\n"); print("\n".join(out))
