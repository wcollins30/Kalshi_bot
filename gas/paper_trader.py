"""Live PAPER trader for the gas favorite-bias strategy. No keys, no real orders.

Runs right after record_books.py on every 15-minute snapshot of the live order books:
  * Opens paper trades by the backtested rule, at the live ask, only if enough contracts sit at that price.
  * Settles open paper trades once Kalshi posts a result.
Ledger: gas/live/paper_trades.csv   Summary: gas/live/paper_summary.md

Rule (from gas/favorite_check*.py):
  favorite = a side whose ask is in [LO, 0.98] with the YES bid-ask spread <= 5c; buy once per market, STAKE dollars.
  KXAAAGASW  (weekly, settles Monday's AAA): any time Sunday ET (last 24h), LO = 0.70
  KXAAAGASD  (national daily, event date D): 17:00-21:59 ET on D-1, LO = 0.70
  KXAAAGASCD* (state change, event date D):  14:00-16:59 ET on D-1 (~12h before AAA posts), LO = 0.90
"""
import csv
import datetime as dt
import os
import sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "backtest"))
import weather_backtest as wb  # noqa: E402

ET = ZoneInfo("America/New_York")
STAKE = 10.0
MAX_SPREAD = 0.05
# No NEW daily national gas bets from Jan 1, 2027 (Will, Dec 29 2026). Open bets still settle and old results stay.
DAILY_NATIONAL_ENDS = dt.date(2027, 1, 1)
LEDGER = os.path.join(HERE, "live", "paper_trades.csv")
FIELDS = ["opened", "strategy", "series", "event", "ticker", "subtitle", "side", "price", "contracts", "fee", "cost",
          "qty_at_price", "spread", "status", "result", "pnl", "settled"]


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def rule_for(series: str, event: str, now_et: dt.datetime):
    d = wb.event_date(event or "")
    if not d:
        return None
    day_before = d - dt.timedelta(days=1)
    if now_et.date() != day_before:
        return None
    h = now_et.hour
    if series == "KXAAAGASW":
        return ("weekly_last24h", 0.70)
    if series == "KXAAAGASD" and 17 <= h <= 21 and now_et.date() < DAILY_NATIONAL_ENDS:
        return ("daily_evening", 0.70)
    if series.startswith("KXAAAGASCD") and 14 <= h <= 16:
        return ("state_change_12h", 0.90)
    return None


def load_ledger():
    if not os.path.exists(LEDGER):
        return []
    return list(csv.DictReader(open(LEDGER)))


def save_ledger(rows):
    os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
    with open(LEDGER, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)


def open_trades(snapshot, ledger, now):
    now_et = now.astimezone(ET)
    have = {r["ticker"] for r in ledger}
    new = []
    for r in snapshot:
        if r["ticker"] in have:
            continue
        rule = rule_for(r["series"], r["event"], now_et)
        if not rule:
            continue
        name, lo = rule
        yb, ya = f(r["yes_bid"]), f(r["yes_ask"])
        if yb is None or ya is None or ya - yb > MAX_SPREAD:
            continue
        for side, price, qty in (("YES", ya, f(r["yes_ask_qty"]) or 0), ("NO", round(1 - yb, 4), f(r["yes_bid_qty"]) or 0)):
            if not lo <= price <= 0.98:
                continue
            c = max(int(STAKE // price), 1)
            if qty < c:
                continue  # not enough contracts at this price: we could not really have filled
            fee = wb.taker_fee(c, price, 0.07)
            new.append(dict(opened=now.isoformat(timespec="seconds"), strategy=name, series=r["series"], event=r["event"],
                            ticker=r["ticker"], subtitle=r.get("subtitle", ""), side=side, price=price, contracts=c, fee=fee,
                            cost=round(c * price + fee, 2), qty_at_price=qty, spread=round(ya - yb, 4), status="open",
                            result="", pnl="", settled=""))
            have.add(r["ticker"])
            break
    return new


def settle(ledger, now):
    n = 0
    for t in ledger:
        if t["status"] != "open":
            continue
        res = wb.kalshi(f"/markets/{t['ticker']}")
        m = (res or {}).get("market") or {}
        if m.get("result") not in ("yes", "no"):
            continue
        won = (m["result"] == "yes") == (t["side"] == "YES")
        c, price, fee = int(t["contracts"]), float(t["price"]), float(t["fee"])
        t.update(status="settled", result=m["result"], settled=now.isoformat(timespec="seconds"),
                 pnl=round(c * ((1 - price) if won else -price) - fee, 2))
        n += 1
    return n


def summary(ledger, now):
    done = [t for t in ledger if t["status"] == "settled"]
    openn = [t for t in ledger if t["status"] == "open"]
    out = ["# Gas favorite strategy: live PAPER results", "",
           f"Updated {now.astimezone(ET).strftime('%Y-%m-%d %H:%M')} ET. Fake money, real live prices. ${STAKE:.0f} per trade.", ""]
    if done:
        pnl = sum(float(t["pnl"]) for t in done)
        cost = sum(float(t["cost"]) for t in done)
        wins = sum(float(t["pnl"]) > 0 for t in done)
        out += [f"- Settled: {len(done)} trades, won {wins} ({wins / len(done):.1%}), P&L ${pnl:,.2f} ({pnl / cost * 100:+.1f}% of money risked)",
                f"- Backtest expectation: roughly +2% to +5% of money risked, win rate ~94-97%"]
        for name in sorted({t["strategy"] for t in done}):
            sub = [t for t in done if t["strategy"] == name]
            p = sum(float(t["pnl"]) for t in sub)
            out.append(f"  - {name}: {len(sub)} trades, won {sum(float(t['pnl']) > 0 for t in sub)}, P&L ${p:,.2f}")
    else:
        out.append("- No settled trades yet.")
    out.append(f"- Open: {len(openn)} trades, ${sum(float(t['cost']) for t in openn):,.2f} at risk")
    out += ["", "| Opened (ET) | Strategy | Market | Side | Price | Contracts | Result | P&L |", "|---|---|---|---|---|---|---|---|"]
    for t in sorted(ledger, key=lambda t: t["opened"], reverse=True)[:60]:
        o = dt.datetime.fromisoformat(t["opened"]).astimezone(ET).strftime("%m-%d %H:%M")
        out.append(f"| {o} | {t['strategy']} | {t['ticker']} {t['subtitle']} | {t['side']} | {float(t['price']) * 100:.0f}c | "
                   f"{t['contracts']} | {t['result'] or 'open'} | {t['pnl']} |")
    with open(os.path.join(HERE, "live", "paper_summary.md"), "w") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out[:8]))


def main(snapshot=None):
    now = dt.datetime.now(dt.timezone.utc)
    if snapshot is None:
        import record_books
        snapshot = record_books.main()
    ledger = load_ledger()
    n_set = settle(ledger, now)
    new = open_trades(snapshot, ledger, now)
    ledger += new
    save_ledger(ledger)
    print(f"paper trader: settled {n_set}, opened {len(new)}")
    summary(ledger, now)


if __name__ == "__main__":
    main()
