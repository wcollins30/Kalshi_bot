"""Wide sweep, step 3: favorite rule (70-98c side, gap <= 5c) on every series in top_wide.txt over the last 12 months.
Main test = bets 24h before close (what the live paper trader does); 6h shown alongside. Bets placed after the
outcome was effectively known are dropped. Pass = >= 60 bets, positive in both halves (by close date), chance it's
a loser <= 10% (resampling whole days). Watch = >= 30 bets, positive, chance it's a loser <= 25%.
Writes scanner/out/report3.md and scanner/out/wide_candidates.txt (passing series not yet live)."""
import collections, csv, datetime as dt, glob, os, random
H = os.path.dirname(os.path.abspath(__file__))
seen = {}
for r in csv.DictReader(open(os.path.join(H, "out", "series_all.csv"))): seen.setdefault(r["series"], r)
live = {l.strip() for l in open(os.path.join(H, "live_series.txt")) if l.strip() and not l.startswith("#")}
bets = []
for f in sorted(glob.glob(os.path.join(H, "out", "fav_wide_*.csv"))):
    for b in csv.DictReader(open(f)):
        for k in ("close", "hrs", "won", "contracts", "after_decided"): b[k] = int(float(b.get(k) or 0))
        for k in ("price", "fee", "pnl", "cost"): b[k] = float(b[k])
        b["day"] = (b["close"] - 4 * 3600) // 86400; b["be"] = b["price"] + b["fee"] / b["contracts"]
        if not b["after_decided"]: bets.append(b)

def stats(xs):
    if not xs: return None
    byd = collections.defaultdict(float)
    for x in xs: byd[x["day"]] += x["pnl"]
    d = list(byd.values()); random.seed(2)
    bs = [sum(random.choice(d) for _ in d) for _ in range(1000)]
    return dict(n=len(xs), won=sum(x["won"] for x in xs) / len(xs), be=sum(x["be"] for x in xs) / len(xs),
                ret=sum(x["pnl"] for x in xs) / sum(x["cost"] for x in xs), lose=sum(b < 0 for b in bs) / 1000)

per = collections.defaultdict(list)
for b in bets: per[b["series"]].append(b)
rows = []
for s, xs in per.items():
    x24 = sorted([b for b in xs if b["hrs"] == 24], key=lambda b: b["close"]); x6 = [b for b in xs if b["hrs"] == 6]
    if len(x24) < 30: continue
    h = len(x24) // 2; a, h1, h2, a6 = stats(x24), stats(x24[:h]), stats(x24[h:]), stats(x6)
    status = ("PASS" if len(x24) >= 60 and h1["ret"] > 0 and h2["ret"] > 0 and a["lose"] <= .10 else
              "Watch" if a["ret"] > 0 and a["lose"] <= .25 else "Fail")
    first = dt.datetime.fromtimestamp(x24[0]["close"], dt.timezone.utc).strftime("%Y-%m")
    rows.append(dict(s=s, title=seen.get(s, {}).get("title", "")[:40], cat=seen.get(s, {}).get("category", "?"), a=a, h1=h1, h2=h2, a6=a6,
                     status=status, live=s in live, first=first))
n = len(rows); passed = [r for r in rows if r["status"] == "PASS"]; watch = [r for r in rows if r["status"] == "Watch"]
now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
L = ["# Wide sweep: favorite rule on every active non-sports Kalshi series (12 months)", "",
     f"Built {now}. {len(per)} series had bets; {n} had 30+ bets at 24h before close. $10 bets at the real bid/ask after fees; "
     "bets after the outcome was effectively known dropped. Pass = 60+ bets, positive in both halves, chance it's a loser <= 10%.", "",
     f"**{len(passed)} pass, {len(watch)} on watch.** By luck alone about {round(n * .03)}-{round(n * .06)} would pass, so treat new passes as candidates for paper testing, not proof.", ""]
hdr = ["| Series | Title | Category | Live? | Bets | Won | Needed | Return | 1st half | 2nd half | Luck | 6h return |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
def line(r):
    a = r["a"]; a6 = r["a6"]
    return (f"| {r['s']} | {r['title']} | {r['cat']} | {'yes' if r['live'] else 'no'} | {a['n']} | {a['won']:.1%} | {a['be']:.1%} | {a['ret']:+.1%} | "
            f"{r['h1']['ret']:+.1%} | {r['h2']['ret']:+.1%} | {a['lose']:.0%} | {'–' if not a6 else f'{a6['ret']:+.1%}'} |")
L += ["## Pass", ""] + hdr + [line(r) for r in sorted(passed, key=lambda r: -r["a"]["ret"])]
L += ["", "## Watch", ""] + hdr + [line(r) for r in sorted(watch, key=lambda r: -r["a"]["ret"])]
live_fail = [r for r in rows if r["live"] and r["status"] == "Fail"]
if live_fail:
    L += ["", "## Live series that FAIL on 12 months (review)", ""] + hdr + [line(r) for r in sorted(live_fail, key=lambda r: r["a"]["ret"])]
cats = collections.defaultdict(list)
for b in bets:
    if b["hrs"] == 24: cats[seen.get(b["series"], {}).get("category", "?")].append(b)
L += ["", "## By category (24h bets)", "", "| Category | Bets | Won | Needed | Return | Luck |", "|---|---|---|---|---|---|"]
for c, xs in sorted(cats.items(), key=lambda kv: -len(kv[1])):
    a = stats(xs); L.append(f"| {c} | {a['n']} | {a['won']:.1%} | {a['be']:.1%} | {a['ret']:+.1%} | {a['lose']:.0%} |")
open(os.path.join(H, "out", "report3.md"), "w").write("\n".join(L) + "\n")
open(os.path.join(H, "out", "wide_candidates.txt"), "w").write("\n".join(r["s"] for r in passed if not r["live"]) + "\n")
print("\n".join(L[:8]))
