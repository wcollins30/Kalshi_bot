"""Save minute-by-minute Kalshi quotes for one 15-minute series. Public data, read only, no keys, no orders.

Usage: python short15/fetch.py KXGOLD15M --max-markets 3500 --budget-min 40 --out quotes_dir
One row per market per minute left (14..1): YES bid/ask and contracts traded in that minute, plus the result."""
import argparse, csv, datetime as dt, gzip, os, random, sys, time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "backtest"))
import weather_backtest as wb

FIELDS = ["series", "ticker", "close", "mins_left", "yes_bid", "yes_ask", "volume", "result"]


def candles(series, ticker, close_ts):
    """[(minute end, bid, ask, volume)], or None if every source failed."""
    params = {"start_ts": close_ts - 16 * 60, "end_ts": close_ts, "period_interval": 1}
    ok = None
    for p in (f"/series/{series}/markets/{ticker}/candlesticks", f"/historical/markets/{ticker}/candlesticks"):
        res = wb.kalshi(p, params)
        if not res or "__error__" in res: continue
        out = []
        for c in res.get("candlesticks") or []:
            q = [c.get("yes_bid"), c.get("yes_ask")]
            q = [wb.to_dollars(wb.pick(x, "close_dollars", "close") if isinstance(x, dict) else x) for x in q]
            if c.get("end_period_ts"): out.append((int(c["end_period_ts"]), *q, float(wb.pick(c, "volume_fp", "volume") or 0)))
        if out: return sorted(out)
        ok = []
    return ok


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("series")
    ap.add_argument("--days", type=int, default=180); ap.add_argument("--max-markets", type=int, default=3500)
    ap.add_argument("--budget-min", type=float, default=40); ap.add_argument("--out", default="quotes_dir")
    ap.add_argument("--min-rows", type=int, default=0, help="exit with an error below this many rows (smoke test)")
    a = ap.parse_args()
    now = dt.datetime.now(dt.timezone.utc); first = now - dt.timedelta(days=a.days)
    keep = {}
    for m in wb.list_settled_markets(a.series, {"min_close_ts": int(first.timestamp())}):
        ct = m.get("close_time")
        if not ct or m.get("result") not in ("yes", "no"): continue
        c = dt.datetime.fromisoformat(ct.replace("Z", "+00:00"))
        if first <= c <= now: keep[m["ticker"]] = (c, m["result"])
    ms = sorted((c, t, r) for t, (c, r) in keep.items())
    print(f"{a.series}: {len(ms)} settled markets" + (f", {ms[0][0]} to {ms[-1][0]}" if ms else ""), flush=True)
    if len(ms) > a.max_markets: ms = [ms[int(i * len(ms) / a.max_markets)] for i in range(a.max_markets)]
    random.Random(11).shuffle(ms)  # a time-budget stop still leaves an even sample over time
    rows, failed, empty, done, t0 = [], 0, 0, 0, time.time()
    for close, tick, result in ms:
        if (time.time() - t0) / 60 > a.budget_min: print("time budget hit"); break
        cts = int(close.timestamp()); cs = candles(a.series, tick, cts); done += 1; time.sleep(0.04)
        if cs is None: failed += 1; continue
        if not cs: empty += 1; continue
        for left in range(14, 0, -1):
            ts = cts - left * 60
            past = [x for x in cs if x[0] <= ts and x[0] > ts - 180]  # last known quote, at most 3 minutes old
            if past:
                e, bid, ask, vol = past[-1]
                rows.append([a.series, tick, close.isoformat(timespec="minutes"), left, bid, ask, vol if e == ts else 0, result])
        if done % 500 == 0: print(f"  {done}/{len(ms)} markets, {len(rows)} rows, {(time.time() - t0) / 60:.0f} min", flush=True)
    print(f"done {done}, failed {failed}, empty {empty}, rows {len(rows)}")
    os.makedirs(a.out, exist_ok=True)
    with gzip.open(os.path.join(a.out, a.series + ".csv.gz"), "wt", newline="") as fh:
        w = csv.writer(fh); w.writerow(FIELDS); w.writerows(rows)
    if len(rows) < a.min_rows: sys.exit(f"only {len(rows)} rows, expected {a.min_rows}")


if __name__ == "__main__": main()
