"""Fed decision odds three ways (paper only): Kalshi KXFEDDECISION/KXFED, Polymarket Fed markets, and 30-day Fed
funds futures (Yahoo, ZQ contracts). Appends a snapshot to fed/out/snapshots.csv every run so gaps can be studied."""
import csv, datetime as dt, json, os, sys, time
import requests
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "backtest"))
import weather_backtest as wb
OUT = os.path.join(H, "out"); os.makedirs(OUT, exist_ok=True)
now = dt.datetime.now(dt.timezone.utc); rows = []
for s in ("KXFEDDECISION", "KXFED"):
    res = wb.kalshi("/markets", {"series_ticker": s, "status": "open", "limit": 1000}) or {}
    for m in res.get("markets", []) if "__error__" not in res else []:
        rows.append(dict(time=now.isoformat(timespec="minutes"), venue="kalshi", id=m["ticker"], question=((m.get("title") or "") + " " + (m.get("yes_sub_title") or ""))[:140],
                         bid=wb.to_dollars(wb.pick(m, "yes_bid_dollars", "yes_bid")), ask=wb.to_dollars(wb.pick(m, "yes_ask_dollars", "yes_ask")), close=m.get("close_time")))
try:
    ev = requests.get("https://gamma-api.polymarket.com/events", params={"closed": "false", "tag_slug": "fed", "limit": 100}, timeout=40).json()
    for e in ev:
        for m in e.get("markets") or []:
            if m.get("closed"): continue
            rows.append(dict(time=now.isoformat(timespec="minutes"), venue="polymarket", id=m.get("slug"), question=(m.get("question") or "")[:140],
                             bid=m.get("bestBid"), ask=m.get("bestAsk"), close=m.get("endDate")))
except Exception as e:
    print("polymarket fed error", e)
try:
    import yfinance as yf
    mcode = "FGHJKMNQUVXZ"
    for k in range(0, 8):
        d = (now.replace(day=1) + dt.timedelta(days=32 * k)).replace(day=1)
        t = f"ZQ{mcode[d.month - 1]}{str(d.year)[-2:]}.CBT"
        h = yf.Ticker(t).history(period="5d")
        if len(h):
            p = float(h["Close"].iloc[-1])
            rows.append(dict(time=now.isoformat(timespec="minutes"), venue="futures", id=t, question=f"Fed funds average {d:%b %Y}, implied {100 - p:.3f}%",
                             bid=round(100 - p, 4), ask=round(100 - p, 4), close=d.isoformat()))
        time.sleep(0.5)
except Exception as e:
    print("futures error", e)
p = os.path.join(OUT, "snapshots.csv"); new = not os.path.exists(p)
with open(p, "a", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["time", "venue", "id", "question", "bid", "ask", "close"])
    if new: w.writeheader()
    w.writerows(rows)
print(f"{len(rows)} rows:", {v: sum(r['venue'] == v for r in rows) for v in ('kalshi', 'polymarket', 'futures')})
for r in rows[:40]: print(" ", r["venue"], r["id"], r["bid"], r["ask"], r["question"][:80])
