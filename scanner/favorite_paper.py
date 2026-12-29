"""Live PAPER trader: the favorite rule on every Kalshi series in scanner/live_series.txt (politics, elections,
rain, diesel, TSA...). Same rule the scanner tested: buy the side whose ask is 70-98c when the bid-ask gap is <= 5c,
1 to 24 hours before the market closes, once per market, $10 per trade, only if enough contracts sit at that price.
Rain bets also log the forecast at entry (fc_pop/fc_mm Open-Meteo, nws_pop NWS 12h periods [flawed window], nws_hr_pop NWS hourly for the calendar day); data only.
Ledger: scanner/live/paper_trades.csv  Summary: scanner/live/paper_summary.md. No keys, no orders."""
import csv, datetime as dt, os, sys, time
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "..", "backtest")); sys.path.insert(0, os.path.join(H, "..", "gas"))
import weather_backtest as wb
from record_books import levels
import rain_forecast
import size_log
sys.path.insert(0, os.path.join(H, "..", "live"))

LEDGER = os.path.join(H, "live", "paper_trades.csv")
FIELDS = ["opened", "series", "event", "ticker", "title", "side", "price", "contracts", "fee", "cost", "qty_at_price", "spread",
          "hours_left", "status", "result", "pnl", "settled", "fc_pop", "fc_mm", "nws_pop", "nws_hr_pop"]
STAKE, MAX_GAP = 10.0, 0.05
# No NEW bets on these from Jan 1, 2027 (midnight ET; Will, Dec 29 2026). Open bets still settle and old results stay.
JAN1 = dt.datetime(2027, 1, 1, 5, tzinfo=dt.timezone.utc)
NO_NEW_BETS_FROM = {"KXDIESELD": JAN1, "KXTRUMPAPPROVE": JAN1}

def ledger():
    return list(csv.DictReader(open(LEDGER))) if os.path.exists(LEDGER) else []

def main():
    now = dt.datetime.now(dt.timezone.utc)
    series = [l.strip() for l in open(os.path.join(H, "live_series.txt")) if l.strip() and not l.startswith("#")]
    led = ledger(); have = {r["ticker"] for r in led}
    # settle
    n_set = 0
    for t in led:
        if t["status"] != "open": continue
        m = ((wb.kalshi(f"/markets/{t['ticker']}") or {}).get("market") or {})
        if m.get("result") in ("yes", "no"):
            won = (m["result"] == "yes") == (t["side"] == "YES"); c, p, fee = int(t["contracts"]), float(t["price"]), float(t["fee"])
            t.update(status="settled", result=m["result"], settled=now.isoformat(timespec="seconds"), pnl=round(c * ((1 - p) if won else -p) - fee, 2)); n_set += 1
    # open
    new = []
    for s in series:
        if s in NO_NEW_BETS_FROM and now >= NO_NEW_BETS_FROM[s]: continue
        res = wb.kalshi("/markets", {"series_ticker": s, "status": "open", "limit": 1000})
        for m in (res or {}).get("markets", []) if res and "__error__" not in res else []:
            if m["ticker"] in have: continue
            try: hrs = (dt.datetime.fromisoformat(m["close_time"].replace("Z", "+00:00")) - now).total_seconds() / 3600
            except Exception: continue
            if not 1 <= hrs <= 24: continue
            ob = wb.kalshi(f"/markets/{m['ticker']}/orderbook", {"depth": 5}); time.sleep(0.03)
            book = (ob or {}).get("orderbook") or (ob or {}).get("orderbook_fp") or {}
            yb, nb = levels(book, "yes"), levels(book, "no")
            if not yb or not nb: continue
            ybid, ybq = yb[0]; nbid, nbq = nb[0]; yask = round(1 - nbid, 4)
            if yask - ybid > MAX_GAP: continue
            for side, price, qty in (("YES", yask, nbq), ("NO", round(1 - ybid, 4), ybq)):
                if not 0.70 <= price <= 0.98: continue
                c = max(int(STAKE // price), 1)
                if qty < c: continue
                fee = wb.taker_fee(c, price, 0.07)
                new.append(dict(opened=now.isoformat(timespec="seconds"), series=s, event=m.get("event_ticker"), ticker=m["ticker"],
                                title=(m.get("title") or "")[:100] + (" | " + m["subtitle"] if m.get("subtitle") else ""), side=side,
                                price=price, contracts=c, fee=fee, cost=round(c * price + fee, 2), qty_at_price=qty,
                                spread=round(yask - ybid, 4), hours_left=round(hrs, 1), status="open", result="", pnl="", settled="",
                                **(rain_forecast.forecast(m["ticker"]) if s == "KXRAIN" else {})))
                size_log.log_entry("favorite", m, side, price, yb, nb, now)
                if os.environ.get("KALSHI_DEMO_ORDERS") == "1":  # demo-exchange shadow order (practice money); never real money
                    try:
                        import executor
                        r = executor.place(m["ticker"], side, price, budget_usd=STAKE)
                        print("demo order", m["ticker"], side, price, r.get("status"), r.get("reason", ""))
                    except Exception as ex:
                        print("demo order failed", m["ticker"], ex)
                have.add(m["ticker"]); break
    led += new
    os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
    with open(LEDGER, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS); w.writeheader(); w.writerows(led)
    done = [t for t in led if t["status"] == "settled"]
    L = ["# Favorite rule, all live categories: PAPER results", "", f"Updated {now.isoformat(timespec='minutes')}. $10 per trade, live prices.", ""]
    if done:
        pnl = sum(float(t["pnl"]) for t in done); cost = sum(float(t["cost"]) for t in done)
        L.append(f"- Settled: {len(done)} trades, won {sum(float(t['pnl']) > 0 for t in done)}, P&L ${pnl:,.2f} ({pnl / cost * 100:+.1f}%)")
        by = {}
        for t in done: by.setdefault(t["series"], []).append(t)
        for s, xs in sorted(by.items()):
            L.append(f"  - {s}: {len(xs)} trades, won {sum(float(t['pnl']) > 0 for t in xs)}, P&L ${sum(float(t['pnl']) for t in xs):,.2f}")
        for side, label in (("YES", "rain"), ("NO", "no rain")):
            xs = [t for t in by.get("KXRAIN", []) if t["side"] == side]
            if xs: L.append(f"    - KXRAIN '{label}' bets: {len(xs)} trades, won {sum(float(t['pnl']) > 0 for t in xs)}, P&L ${sum(float(t['pnl']) for t in xs):,.2f}")
    else:
        L.append("- No settled trades yet.")
    L.append(f"- Open: {sum(t['status'] == 'open' for t in led)}")
    open(os.path.join(H, "live", "paper_summary.md"), "w").write("\n".join(L) + "\n")
    print(f"favorite paper: settled {n_set}, opened {len(new)}")
    try: size_log.update()
    except Exception as ex: print("size log update failed", ex)

if __name__ == "__main__":
    main()
