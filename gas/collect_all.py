"""Collect every settled Kalshi gas market EXCEPT the daily "above" ladders (already in results/raw).

Covers: state daily change markets (KXAAAGASCD*), weekly/monthly/yearly national and state markets.
For each market: hourly candles for (up to) the last 30 days before close -> results/raw2/quotes_<shard>.csv.gz
Paper only, public data.
"""
import argparse
import csv
import datetime as dt
import gzip
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backtest"))
import weather_backtest as wb  # noqa: E402
from collect import hourly_candles  # noqa: E402


def gas_series() -> list[str]:
    out, cursor = [], None
    for _ in range(50):
        params = {"limit": 1000}
        if cursor:
            params["cursor"] = cursor
        res = wb.kalshi("/series", params)
        if not res or "__error__" in res:
            break
        for s in res.get("series") or []:
            t = s.get("ticker", "")
            daily_above = t.startswith("KXAAAGASD") and len(t) in (9, 11)
            if t.startswith("KXAAAGAS") and not daily_above:
                out.append(t)
        cursor = res.get("cursor")
        if not cursor:
            break
    return sorted(set(out))


def main(shard: int, nshards: int):
    t0 = time.time()
    ser = gas_series()
    mine = [s for i, s in enumerate(ser) if i % nshards == shard]
    wb.log(f"gas series (non-daily-ladder): {len(ser)}; shard {shard}: {mine}")
    base = os.path.join(os.path.dirname(__file__), "results", "raw2")
    os.makedirs(base, exist_ok=True)
    rows = []
    for s in mine:
        ms = [m for m in wb.list_settled_markets(s) if m.get("result") in ("yes", "no")]
        n = 0
        for m in ms:
            try:
                o = int(dt.datetime.fromisoformat(m["open_time"].replace("Z", "+00:00")).timestamp())
                c = int(dt.datetime.fromisoformat(m["close_time"].replace("Z", "+00:00")).timestamp())
            except Exception:
                continue
            o = max(o, c - 30 * 86400)
            cs = hourly_candles(s, m["ticker"], o, c + 3600)
            n += 1
            time.sleep(0.04)
            for end, bid, ask, last, vol in cs or []:
                rows.append(dict(series=s, event=m.get("event_ticker"), ticker=m["ticker"], subtitle=m.get("subtitle") or "",
                                 strike_type=m.get("strike_type"), floor=m.get("floor_strike"), cap=m.get("cap_strike"),
                                 expiration_value=m.get("expiration_value"), result=m["result"], close_ts=c,
                                 end_ts=end, bid=bid, ask=ask, last=last, volume=vol))
        wb.log(f"  {s}: {len(ms)} markets, {n} candle requests, {(time.time() - t0) / 60:.0f} min")
    with gzip.open(os.path.join(base, f"quotes_{shard}.csv.gz"), "wt", newline="") as fh:
        if rows:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    with open(os.path.join(base, f"log_{shard}.txt"), "w") as fh:
        fh.write("\n".join(wb.LOG) + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", type=int, default=0)
    ap.add_argument("--nshards", type=int, default=1)
    a = ap.parse_args()
    main(a.shard, a.nshards)
