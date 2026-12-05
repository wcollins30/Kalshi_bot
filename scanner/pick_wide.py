"""Wide sweep, step 1: every non-sports, non-crypto Kalshi series that trades often enough to matter
(>= 8 events and >= $2k volume in the last 90 days, not 15-minute or hourly). Writes scanner/out/top_wide.txt."""
import csv, os
H = os.path.dirname(os.path.abspath(__file__))
seen = {}
for r in csv.DictReader(open(os.path.join(H, "out", "series_all.csv"))): seen.setdefault(r["series"], r)
ok = []
for s, r in seen.items():
    ev, vol = int(float(r["events"] or 0)), int(float(r["volume"] or 0))
    if r["category"] in ("Sports", "Crypto") or r["frequency"] in ("fifteen_min", "hourly"): continue
    if ev >= 8 and vol >= 2000: ok.append((vol, s))
ok.sort(reverse=True)
open(os.path.join(H, "out", "top_wide.txt"), "w").write("\n".join(s for _, s in ok) + "\n")
print(f"wide sweep universe: {len(ok)} series")
