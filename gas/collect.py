"""Collect Kalshi daily AAA gas-price markets (national + states) for a backtest. Paper only, public data.

For each daily "above $X" series (KXAAAGASD, KXAAAGASD<state>):
  * every settled event's AAA value (expiration_value) -> values_<shard>.csv  (our free AAA history)
  * for strikes within +-BAND of the previous day's AAA value: hourly candles over the market's
    whole life (one request per market) -> quotes_<shard>.csv.gz
Analysis is done separately (gas/analyze.py) so we can iterate without re-downloading.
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


def daily_series() -> list[str]:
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
            if t.startswith("KXAAAGASD") and (len(t) == 9 or len(t) == 11):
                out.append(t)
        cursor = res.get("cursor")
        if not cursor:
            break
    return sorted(set(out))


def hourly_candles(series, ticker, start_ts, end_ts):
    params = {"start_ts": start_ts, "end_ts": end_ts, "period_interval": 60}
    for p in (f"/series/{series}/markets/{ticker}/candlesticks", f"/historical/markets/{ticker}/candlesticks"):
        res = wb.kalshi(p, params)
        if not res or "__error__" in res:
            continue
        rows = []
        for c in res.get("candlesticks") or []:
            yb, ya, pr = c.get("yes_bid") or {}, c.get("yes_ask") or {}, c.get("price") or {}
            g = lambda d: wb.to_dollars(wb.pick(d, "close_dollars", "close")) if isinstance(d, dict) else wb.to_dollars(d)
            rows.append((c.get("end_period_ts"), g(yb), g(ya), g(pr), float(wb.pick(c, "volume_fp", "volume") or 0)))
        return rows
    return None


def main(shard: int, nshards: int, band: float):
    t0 = time.time()
    ser = daily_series()
    wb.log(f"daily gas series found: {len(ser)}")
    mine = [s for i, s in enumerate(ser) if i % nshards == shard]
    wb.log(f"shard {shard}/{nshards}: {mine}")
    base = os.path.join(os.path.dirname(__file__), "results", "raw")
    os.makedirs(base, exist_ok=True)
    vals, quotes = [], []
    for s in mine:
        ms = [m for m in wb.list_settled_markets(s) if m.get("result") in ("yes", "no") and m.get("strike_type") == "greater"]
        ev: dict[dt.date, list] = {}
        for m in ms:
            d = wb.event_date(m.get("event_ticker", ""))
            if d:
                ev.setdefault(d, []).append(m)
        v = {}
        for d, lst in ev.items():
            try:
                v[d] = float(lst[0].get("expiration_value"))
            except (TypeError, ValueError):
                pass
        for d in sorted(v):
            vals.append(dict(series=s, date=d.isoformat(), value=v[d], n_markets=len(ev[d])))
        n_req = 0
        for d in sorted(ev):
            ref = v.get(d - dt.timedelta(days=1))
            if ref is None:
                continue
            for m in ev[d]:
                k = m.get("floor_strike")
                if k is None or abs(float(k) - ref) > band:
                    continue
                try:
                    o = int(dt.datetime.fromisoformat(m["open_time"].replace("Z", "+00:00")).timestamp())
                    c = int(dt.datetime.fromisoformat(m["close_time"].replace("Z", "+00:00")).timestamp())
                except Exception:
                    continue
                rows = hourly_candles(s, m["ticker"], o, c + 3600)
                n_req += 1
                time.sleep(0.04)
                for end, bid, ask, last, vol in rows or []:
                    quotes.append(dict(series=s, date=d.isoformat(), ticker=m["ticker"], strike=float(k), end_ts=end,
                                       bid=bid, ask=ask, last=last, volume=vol, result=m["result"],
                                       close_ts=c))
        wb.log(f"  {s}: {len(ms)} markets, {len(v)} days of values, {n_req} candle requests, "
               f"{(time.time() - t0) / 60:.0f} min")
    with open(os.path.join(base, f"values_{shard}.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["series", "date", "value", "n_markets"])
        w.writeheader()
        w.writerows(vals)
    with gzip.open(os.path.join(base, f"quotes_{shard}.csv.gz"), "wt", newline="") as fh:
        if quotes:
            w = csv.DictWriter(fh, fieldnames=list(quotes[0]))
            w.writeheader()
            w.writerows(quotes)
    with open(os.path.join(base, f"log_{shard}.txt"), "w") as fh:
        fh.write("\n".join(wb.LOG) + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", type=int, default=0)
    ap.add_argument("--nshards", type=int, default=1)
    ap.add_argument("--band", type=float, default=0.025, help="strikes within this many $ of yesterday's value")
    a = ap.parse_args()
    main(a.shard, a.nshards, a.band)
