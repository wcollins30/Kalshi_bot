"""TSA markets backtest data (paper only): Kalshi KXTSAD/KXTSAW settled markets with hourly prices, plus TSA's own
published daily checkpoint counts from tsa.gov. Writes tsa/out/*.csv(.gz)."""
import csv, datetime as dt, gzip, io, os, re, sys, time
import requests
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "backtest")); sys.path.insert(0, os.path.join(H, "..", "gas"))
import weather_backtest as wb
from collect import hourly_candles
OUT = os.path.join(H, "out"); os.makedirs(OUT, exist_ok=True)

# 1) TSA's published numbers (current year page + past-year pages)
rows = {}
for url in ["https://www.tsa.gov/travel/passenger-volumes"] + [f"https://www.tsa.gov/travel/passenger-volumes/{y}" for y in (2025, 2024, 2023)]:
    try:
        t = requests.get(url, timeout=60, headers={"User-Agent": "Mozilla/5.0"}).text
    except Exception as e:
        print("tsa fetch failed", url, e); continue
    for d, n in re.findall(r"(\d{1,2}/\d{1,2}/\d{4})</td>\s*<td[^>]*>\s*([\d,]+)", t):
        rows[dt.datetime.strptime(d, "%m/%d/%Y").date().isoformat()] = int(n.replace(",", ""))
    print(url, "->", len(rows), "days so far", flush=True)
with open(os.path.join(OUT, "tsa_daily.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["date", "travelers"]); [w.writerow([d, rows[d]]) for d in sorted(rows)]

# 2) Kalshi markets
q = []
for s in ("KXTSAD", "KXTSAW"):
    ms = [m for m in wb.list_settled_markets(s) if m.get("result") in ("yes", "no")]
    print(s, len(ms), "settled markets", flush=True)
    for m in ms:
        try:
            o = int(dt.datetime.fromisoformat(m["open_time"].replace("Z", "+00:00")).timestamp())
            c = int(dt.datetime.fromisoformat(m["close_time"].replace("Z", "+00:00")).timestamp())
        except Exception:
            continue
        cs = hourly_candles(s, m["ticker"], max(o, c - 10 * 86400), c + 3600) or []
        time.sleep(0.04)
        for end, bid, ask, last, vol in cs:
            q.append(dict(series=s, event=m.get("event_ticker"), ticker=m["ticker"], strike_type=m.get("strike_type"),
                          floor=m.get("floor_strike"), cap=m.get("cap_strike"), value=m.get("expiration_value"), result=m["result"],
                          close_ts=c, end_ts=end, bid=bid, ask=ask, volume=vol))
with gzip.open(os.path.join(OUT, "kalshi_quotes.csv.gz"), "wt", newline="") as fh:
    if q:
        w = csv.DictWriter(fh, fieldnames=list(q[0])); w.writeheader(); w.writerows(q)
print("quotes", len(q))
