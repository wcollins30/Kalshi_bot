"""Snapshot live order books for every open Kalshi gas market. Paper only, public data, no orders.

Appends one row per market to gas/live/books_<UTC date>.csv:
  time, series, event, ticker, close_time, yes_bid, yes_bid_qty, yes_ask, yes_ask_qty, depth within 2c of each side, volume
YES ask = 1 - best NO bid (Kalshi books only list bids on each side).
"""
import csv
import datetime as dt
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backtest"))
import weather_backtest as wb  # noqa: E402
from collect_all import gas_series  # noqa: E402

FIELDS = ["time", "series", "event", "ticker", "subtitle", "close_time", "yes_bid", "yes_bid_qty", "yes_ask", "yes_ask_qty",
          "bid_depth_2c", "ask_depth_2c", "volume", "last"]


def levels(book: dict, side: str) -> list[tuple[float, float]]:
    """[(price $, qty)] best first, for bids on one side; handles cents and dollar formats."""
    raw = book.get(f"{side}_dollars") or book.get(side) or []
    out = []
    for lv in raw:
        try:
            p, q = float(lv[0]), float(lv[1])
        except (TypeError, ValueError, IndexError):
            continue
        out.append((p / 100 if p > 1 else p, q))
    return sorted(out, key=lambda x: -x[0])


def main():
    now = dt.datetime.now(dt.timezone.utc)
    ser = gas_series() + ["KXAAAGASD"]
    rows = []
    for s in sorted(set(ser)):
        res = wb.kalshi("/markets", {"series_ticker": s, "status": "open", "limit": 1000})
        for m in (res or {}).get("markets", []) if res and "__error__" not in res else []:
            ob = wb.kalshi(f"/markets/{m['ticker']}/orderbook", {"depth": 10})
            time.sleep(0.03)
            book = (ob or {}).get("orderbook") or (ob or {}).get("orderbook_fp") or {}
            yb, nb = levels(book, "yes"), levels(book, "no")
            yes_bid, yes_bid_q = (yb[0] if yb else (None, 0))
            no_bid, no_bid_q = (nb[0] if nb else (None, 0))
            yes_ask = None if no_bid is None else round(1 - no_bid, 4)
            rows.append(dict(time=now.isoformat(timespec="seconds"), series=s, event=m.get("event_ticker"), ticker=m["ticker"],
                             subtitle=m.get("subtitle") or m.get("yes_sub_title") or "", close_time=m.get("close_time"),
                             yes_bid=yes_bid, yes_bid_qty=yes_bid_q, yes_ask=yes_ask, yes_ask_qty=no_bid_q,
                             bid_depth_2c=sum(q for p, q in yb if yes_bid is not None and p >= yes_bid - 0.02),
                             ask_depth_2c=sum(q for p, q in nb if no_bid is not None and p >= no_bid - 0.02),
                             volume=m.get("volume_fp") or m.get("volume"), last=m.get("last_price_dollars") or m.get("last_price")))
    d = os.path.join(os.path.dirname(__file__), "live")
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, f"books_{now.date().isoformat()}.csv")
    new = not os.path.exists(path)
    with open(path, "a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        if new:
            w.writeheader()
        w.writerows(rows)
    print(f"{now.isoformat()}: {len(rows)} open gas markets recorded -> {path}")
    for x in wb.LOG[-5:]:
        print(x)
    return rows


if __name__ == "__main__":
    main()
