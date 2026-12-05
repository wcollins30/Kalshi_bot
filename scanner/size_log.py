"""Size/slippage logger for the paper traders (data only; changes no bets).

For every new paper bet it asks: what if this bet had been $25, $50 or $100 instead of $10?
- one-shot: buy the whole amount right now, walking up the order book (up to 5 price levels).
- split:    buy at most 50% of what sits at the best price now; then, every 15-minute check (up to 8 checks,
            about 2 hours), buy more only if the best price is within 1c of the original signal price, again
            capped at 50% of the best level. Whatever is still unbought after that is skipped.
Each version is settled with the market, so we can compare P&L and return against the $10 bet at the signal price.

Ledger: scanner/live/size_log.csv   Summary: scanner/live/size_summary.md
Hooked into scanner/favorite_paper.py (source "favorite") and scanner/rain_model_paper.py (source "storm").
"""
import csv, datetime as dt, os, sys, time
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "..", "backtest")); sys.path.insert(0, os.path.join(H, "..", "gas"))
import weather_backtest as wb
from record_books import levels

LOG = os.path.join(H, "live", "size_log.csv")
SUMMARY = os.path.join(H, "live", "size_summary.md")
BASE = 10.0
SIZES = (25, 50, 100)
DEPTH_SHARE, MAX_DRIFT, MAX_CHECKS, FEE = 0.5, 0.01, 8, 0.07

FIELDS = ["opened", "source", "ticker", "series", "side", "signal_price", "best_qty", "best_depth_usd"]
for _s in SIZES:
    FIELDS += [f"one_{_s}_c", f"one_{_s}_cost", f"one_{_s}_avg", f"split_{_s}_c", f"split_{_s}_cost", f"split_{_s}_left", f"split_{_s}_checks"]
FIELDS += ["split_done", "status", "result", "settled"]


def asks_for(side, yb, nb):
    """Ask levels [(price, qty)] cheapest first for buying `side`. YES asks come from NO bids and vice versa."""
    src = nb if side == "YES" else yb
    return sorted(((round(1 - p, 4), q) for p, q in src), key=lambda x: x[0])


def walk(asks, dollars, max_price=None, max_qty=None):
    """Greedy buy up the book. Returns (contracts, cost incl. taker fee). Fee is charged per price level."""
    c_tot, cost = 0, 0.0
    for price, qty in asks:
        if max_price is not None and price > max_price + 1e-9: break
        avail = int(qty)
        if max_qty is not None: avail = min(avail, int(max_qty - c_tot))
        if avail <= 0: break
        # largest c at this level that keeps total spend (incl. fee) within budget
        c = min(avail, int((dollars - cost) // price))
        while c > 0 and cost + c * price + wb.taker_fee(c, price, FEE) > dollars + 1e-9: c -= 1
        if c <= 0: break
        cost += c * price + wb.taker_fee(c, price, FEE); c_tot += c
        if max_qty is not None and c_tot >= max_qty: break
    return c_tot, round(cost, 2)


def load():
    return list(csv.DictReader(open(LOG))) if os.path.exists(LOG) else []


def save(rows):
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, extrasaction="ignore"); w.writeheader(); w.writerows(rows)


def log_entry(source, market, side, price, yb, nb, now=None):
    """Call right after a paper bet is opened, with the order-book levels used for that decision. Never raises."""
    try:
        now = now or dt.datetime.now(dt.timezone.utc)
        rows = load()
        if any(r["ticker"] == market["ticker"] and r["source"] == source for r in rows): return
        asks = asks_for(side, yb, nb)
        if not asks: return
        best_p, best_q = asks[0]
        r = dict(opened=now.isoformat(timespec="seconds"), source=source, ticker=market["ticker"],
                 series=market.get("event_ticker", market["ticker"]).split("-")[0], side=side, signal_price=price,
                 best_qty=best_q, best_depth_usd=round(best_p * best_q, 2), split_done="0", status="open", result="", settled="")
        for s in SIZES:
            c, cost = walk(asks, s)
            r[f"one_{s}_c"], r[f"one_{s}_cost"] = c, cost
            r[f"one_{s}_avg"] = round((cost / c) if c else 0, 4)
            c2, cost2 = walk(asks, s, max_price=best_p, max_qty=DEPTH_SHARE * best_q)
            r[f"split_{s}_c"], r[f"split_{s}_cost"] = c2, cost2
            r[f"split_{s}_left"], r[f"split_{s}_checks"] = round(s - cost2, 2), 1
        rows.append(r); save(rows)
    except Exception as ex:
        print("size_log entry failed", market.get("ticker"), ex)


def update(now=None):
    """Every 15 min: buy more for unfinished splits, settle finished markets, rewrite the summary."""
    now = now or dt.datetime.now(dt.timezone.utc)
    rows = load(); n_fill = n_set = 0
    for r in rows:
        if r["status"] != "open": continue
        m = ((wb.kalshi(f"/markets/{r['ticker']}") or {}).get("market") or {}); time.sleep(0.03)
        if m.get("result") in ("yes", "no"):
            r.update(status="settled", result=m["result"], settled=now.isoformat(timespec="seconds"), split_done="1"); n_set += 1
            continue
        if r["split_done"] == "1": continue
        if m.get("status") not in (None, "active", "open"):
            r["split_done"] = "1"; continue
        ob = wb.kalshi(f"/markets/{r['ticker']}/orderbook", {"depth": 5}); time.sleep(0.03)
        book = (ob or {}).get("orderbook") or (ob or {}).get("orderbook_fp") or {}
        asks = asks_for(r["side"], levels(book, "yes"), levels(book, "no"))
        still = False
        for s in SIZES:
            left, checks = float(r[f"split_{s}_left"]), int(r[f"split_{s}_checks"])
            if left < float(r["signal_price"]) or checks >= MAX_CHECKS: continue
            if asks and asks[0][0] <= float(r["signal_price"]) + MAX_DRIFT + 1e-9:
                c, cost = walk(asks, left, max_price=asks[0][0], max_qty=DEPTH_SHARE * asks[0][1])
                if c:
                    r[f"split_{s}_c"] = int(r[f"split_{s}_c"]) + c
                    r[f"split_{s}_cost"] = round(float(r[f"split_{s}_cost"]) + cost, 2)
                    r[f"split_{s}_left"] = round(left - cost, 2); n_fill += 1
            r[f"split_{s}_checks"] = checks + 1
            if float(r[f"split_{s}_left"]) >= float(r["signal_price"]) and checks + 1 < MAX_CHECKS: still = True
        if not still: r["split_done"] = "1"
    save(rows); summary(rows, now)
    print(f"size log: split fills {n_fill}, settled {n_set}, rows {len(rows)}")


def _pnl(c, cost, won):
    return (c if won else 0) - cost


def summary(rows, now):
    done = [r for r in rows if r["status"] == "settled"]
    L = ["# Bet size test: what if the paper bets were bigger? (PAPER, data only)", "",
         f"Updated {now.isoformat(timespec='minutes')}. Each paper bet is re-priced at $25/$50/$100 from the live order book.",
         "- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, "
         "only within 1c of the signal price, for up to ~2 hours.",
         f"- Bets logged: {len(rows)} ({sum(r['status'] == 'open' for r in rows)} open, {len(done)} settled).", ""]
    if not rows:
        L.append("No bets logged yet.")
    groups = {}
    for r in rows: groups.setdefault(r["series"] + ("" if r["source"] == "favorite" else " (storm filter)"), []).append(r)
    L += ["## Fills (all logged bets)", "",
          "| Market | Bets | Median $ at best price | " + " | ".join(f"${s} one-shot slip / filled | ${s} split filled" for s in SIZES) + " |",
          "|---|---|---|" + "---|---|" * len(SIZES)]
    for g, xs in sorted(groups.items()):
        dep = sorted(float(r["best_depth_usd"]) for r in xs)[len(xs) // 2]
        cells = []
        for s in SIZES:
            slips = [(float(r[f"one_{s}_avg"]) - float(r["signal_price"])) * 100 for r in xs if int(r[f"one_{s}_c"])]
            fill1 = sum(float(r[f"one_{s}_cost"]) for r in xs) / (s * len(xs)) * 100
            fill2 = sum(float(r[f"split_{s}_cost"]) for r in xs) / (s * len(xs)) * 100
            cells.append(f"{(sum(slips) / len(slips)) if slips else 0:+.1f}c / {fill1:.0f}% | {fill2:.0f}%")
        L.append(f"| {g} | {len(xs)} | ${dep:,.0f} | " + " | ".join(cells) + " |")
    if done:
        L += ["", "## Settled results (return on money actually spent)", "",
              "| Market | Bets | $10 at signal price | " + " | ".join(f"${s} one-shot | ${s} split" for s in SIZES) + " |",
              "|---|---|---|" + "---|---|" * len(SIZES)]
        dg = {}
        for r in done: dg.setdefault(r["series"] + ("" if r["source"] == "favorite" else " (storm filter)"), []).append(r)
        dg["**All**"] = done
        for g, xs in dg.items():
            def cell(kind, s):
                pnl = cost = 0.0
                for r in xs:
                    won = (r["result"] == "yes") == (r["side"] == "YES")
                    if kind == "base":
                        p = float(r["signal_price"]); c = max(int(BASE // p), 1); k = c * p + wb.taker_fee(c, p, FEE)
                    else:
                        c, k = int(r[f"{kind}_{s}_c"]), float(r[f"{kind}_{s}_cost"])
                    pnl += _pnl(c, k, won); cost += k
                return f"${pnl:+,.2f} ({(pnl / cost * 100) if cost else 0:+.1f}%)"
            L.append(f"| {g} | {len(xs)} | {cell('base', 0)} | " + " | ".join(f"{cell('one', s)} | {cell('split', s)}" for s in SIZES) + " |")
    L += ["", "Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).",
          "Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules."]
    os.makedirs(os.path.dirname(SUMMARY), exist_ok=True)
    open(SUMMARY, "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    update()
