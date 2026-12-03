"""Combine stage A and pick the series worth testing: frequent (many events) and liquid."""
import csv, glob, os, sys
H = os.path.dirname(os.path.abspath(__file__))
rows = [r for f in glob.glob(os.path.join(H, "out", "series_*.csv")) for r in csv.DictReader(open(f))]
for r in rows:
    for k in ("settled", "events", "volume"): r[k] = int(float(r[k] or 0))
ok = [r for r in rows if r["events"] >= 20 and r["volume"] >= 20000]
ok.sort(key=lambda r: -(r["volume"] * min(r["events"], 90)))
n = int(sys.argv[1]) if len(sys.argv) > 1 else 150
with open(os.path.join(H, "out", "series_all.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(sorted(rows, key=lambda r: -r["volume"]))
with open(os.path.join(H, "out", "top.txt"), "w") as fh:
    fh.write("\n".join(r["series"] for r in ok[:n]) + "\n")
print(f"series {len(rows)}, with >=20 events and >=20k volume in 90 days: {len(ok)}; testing top {min(n, len(ok))}")
