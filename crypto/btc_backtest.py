"""Backtest: Kalshi daily Bitcoin "above $X at 5 pm ET" markets (KXBTCD) vs volatility models.

Paper only. Public data, no keys, no orders.

For each settled daily event (5 pm ET close):
  1. Decision times: 10:00 and 14:00 ET on the day (configurable).
  2. Bitcoin price at that time (Coinbase hourly candles, Deribit as fallback).
  3. Volatility, two ways:
       a. "iv": Deribit DVOL index (options-implied, annualized) at that hour,
       b. "rv": realized volatility of the previous 24 hourly returns.
  4. Chance BTC finishes above each strike: lognormal, no drift.
  5. Compare with Kalshi's ask/bid at that hour (hourly candles); paper-trade YES or NO
     when the edge beats the fee plus a margin. Only strikes the market prices between
     5c and 95c are considered (where there is real trading).
  6. Score with the actual result.
Outputs: crypto/results/<model>/summary.md, trades.csv, quotes.csv
"""

from __future__ import annotations

import argparse
import bisect
import csv
import datetime as dt
import math
import os
import random
import sys
import time
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backtest"))
import weather_backtest as wb  # noqa: E402

ET = ZoneInfo("America/New_York")
SERIES = "KXBTCD"


def coinbase_hourly(start: dt.datetime, end: dt.datetime) -> dict[int, float]:
    """Hourly BTC-USD closes keyed by candle START unix time."""
    out: dict[int, float] = {}
    cur = start
    while cur < end:
        nxt = min(cur + dt.timedelta(hours=290), end)
        res = wb.get_json("https://api.exchange.coinbase.com/products/BTC-USD/candles",
                          {"granularity": 3600, "start": cur.isoformat(), "end": nxt.isoformat()})
        if isinstance(res, list):
            for row in res:  # [time, low, high, open, close, volume]
                out[int(row[0])] = float(row[4])
        else:
            wb.log(f"  coinbase gap {cur} -> {res if isinstance(res, dict) else 'no data'}")
        cur = nxt
        time.sleep(0.35)
    return out


def deribit_hourly(start: dt.datetime, end: dt.datetime) -> dict[int, float]:
    out: dict[int, float] = {}
    cur = start
    while cur < end:
        nxt = min(cur + dt.timedelta(days=200), end)
        res = wb.get_json("https://www.deribit.com/api/v2/public/get_tradingview_chart_data",
                          {"instrument_name": "BTC-PERPETUAL", "resolution": "60",
                           "start_timestamp": int(cur.timestamp() * 1000), "end_timestamp": int(nxt.timestamp() * 1000)})
        r = (res or {}).get("result") or {}
        for t, c in zip(r.get("ticks", []), r.get("close", [])):
            out[int(t // 1000)] = float(c)
        cur = nxt
        time.sleep(0.3)
    return out


def dvol_hourly(start: dt.datetime, end: dt.datetime) -> dict[int, float]:
    """Deribit DVOL (annualized implied vol, %) hourly closes keyed by start time."""
    out: dict[int, float] = {}
    cur = start
    while cur < end:
        nxt = min(cur + dt.timedelta(days=40), end)
        res = wb.get_json("https://www.deribit.com/api/v2/public/get_volatility_index_data",
                          {"currency": "BTC", "resolution": "3600",
                           "start_timestamp": int(cur.timestamp() * 1000), "end_timestamp": int(nxt.timestamp() * 1000)})
        rows = ((res or {}).get("result") or {}).get("data") or []
        if not rows:
            wb.log(f"  dvol gap {cur.date()}: {str(res)[:150]}")
        for row in rows:  # [ts_ms, open, high, low, close]
            out[int(row[0] // 1000)] = float(row[4])
        cur = nxt
        time.sleep(0.3)
    return out


def last_at_or_before(series: dict[int, float], keys: list[int], ts: int) -> float | None:
    i = bisect.bisect_right(keys, ts) - 1
    if i < 0 or ts - keys[i] > 2 * 3600:
        return None
    return series[keys[i]]


def prob_above(spot: float, strike: float, sigma_annual: float, hours: float) -> float:
    if hours <= 0 or sigma_annual <= 0:
        return 1.0 if spot > strike else 0.0
    s = sigma_annual * math.sqrt(hours / 8760.0)
    d2 = (math.log(spot / strike) - 0.5 * s * s) / s
    return wb.norm_cdf(d2)


def run(days: int, hours_et: list[int], stake: float, min_edge: float, fee_coef: float,
        max_trades: int, models: list[str], band: float = 0.03) -> None:
    wb.log(f"=== BTC daily ({SERIES}), last {days} days, decisions {hours_et} ET ===")
    s = wb.kalshi(f"/series/{SERIES}")
    if s and "__error__" not in s:
        si = s.get("series", s)
        wb.log(f"  series: {si.get('title')} | fee {si.get('fee_type')} x{si.get('fee_multiplier')} | "
               f"sources {str(si.get('settlement_sources'))[:200]}")
    today = dt.datetime.now(dt.timezone.utc)
    first = today - dt.timedelta(days=days)
    events: dict[str, list[dict]] = {}
    d = (today.astimezone(ET) - dt.timedelta(days=1)).date()
    misses = 0
    while d >= first.astimezone(ET).date():
        et_ = f"{SERIES}-{d.strftime('%y%b%d').upper()}17"
        ms = []
        for path in ("/markets", "/historical/markets"):
            res = wb.kalshi(path, {"event_ticker": et_, "limit": 1000})
            if res and "__error__" not in res and res.get("markets"):
                ms = res["markets"]
                break
        if not ms:
            misses += 1
        for m in ms:
            ct = m.get("close_time") or m.get("expiration_time")
            if not ct or m.get("result") not in ("yes", "no"):
                continue
            m["_close"] = dt.datetime.fromisoformat(ct.replace("Z", "+00:00"))
            events.setdefault(et_, []).append(m)
        d -= dt.timedelta(days=1)
        time.sleep(0.05)
    wb.log(f"  event lookups with no markets: {misses}")
    st_types = {}
    for ms in events.values():
        for m in ms:
            st_types[m.get("strike_type")] = st_types.get(m.get("strike_type"), 0) + 1
    wb.log(f"  daily 5 pm events: {len(events)}, markets {sum(len(v) for v in events.values())}, strike types {st_types}")
    if not events:
        return

    start = min(m["_close"] for ms in events.values() for m in ms) - dt.timedelta(days=3)
    end = today
    px = coinbase_hourly(start, end)
    src = "coinbase"
    if len(px) < 24 * days * 0.8:
        wb.log(f"  coinbase returned {len(px)} hours; trying deribit")
        px2 = deribit_hourly(start, end)
        if len(px2) > len(px):
            px, src = px2, "deribit perpetual"
    pk = sorted(px)
    wb.log(f"  price source {src}: {len(px)} hourly closes")
    dv = dvol_hourly(start, end)
    dk = sorted(dv)
    wb.log(f"  DVOL: {len(dv)} hourly values")

    def rv_at(ts: int) -> float | None:
        closes = []
        for k in range(25):
            v = last_at_or_before(px, pk, ts - k * 3600)
            if v is None:
                return None
            closes.append(v)
        rets = [math.log(closes[i] / closes[i + 1]) for i in range(24)]
        mu = sum(rets) / 24
        var = sum((r - mu) ** 2 for r in rets) / 23
        return math.sqrt(var * 8760)

    quotes = []
    for et_, ms in sorted(events.items()):
        close = ms[0]["_close"]
        for h in hours_et:
            dl = close.astimezone(ET).replace(hour=h, minute=0)
            ts = int(dl.timestamp())
            # price known at decision = close of the candle that ended at the decision hour
            spot = last_at_or_before(px, pk, ts - 3600)
            if spot is None:
                continue
            iv = last_at_or_before(dv, dk, ts - 3600)
            rv = rv_at(ts - 3600)
            hrs = (close - dl).total_seconds() / 3600
            for m in ms:
                k = m.get("floor_strike") if m.get("floor_strike") is not None else m.get("cap_strike")
                if k is None:
                    continue
                st = m.get("strike_type")
                if abs(float(k) / spot - 1) > band:
                    continue
                q = wb.candle_quote(SERIES, m["ticker"], ts)
                time.sleep(0.05)
                if not q or q.get("empty") or q.get("bid") is None or q.get("ask") is None:
                    continue
                mid = (q["bid"] + q["ask"]) / 2
                if not 0.05 <= mid <= 0.95:
                    continue
                pr = {}
                for name, sig in (("iv", None if iv is None else iv / 100), ("rv", rv)):
                    if sig is None:
                        continue
                    pa = prob_above(spot, float(k), sig, hrs)
                    pr[name] = pa if st in ("greater", "greater_or_equal", None) else 1 - pa
                quotes.append(dict(event=et_, ticker=m["ticker"], hour=h, hours_left=round(hrs, 2), spot=round(spot, 2),
                                   strike=k, strike_type=st, iv=iv, rv=None if rv is None else round(rv * 100, 1),
                                   p_iv=round(pr["iv"], 4) if "iv" in pr else None,
                                   p_rv=round(pr["rv"], 4) if "rv" in pr else None,
                                   bid=q["bid"], ask=q["ask"], result=m["result"]))
    wb.log(f"  priced quotes (mid 5-95c): {len(quotes)}")
    base = os.path.join(os.path.dirname(__file__), "results")
    os.makedirs(base, exist_ok=True)
    with open(os.path.join(base, "quotes.csv"), "w", newline="") as fh:
        if quotes:
            w = csv.DictWriter(fh, fieldnames=list(quotes[0]))
            w.writeheader()
            w.writerows(quotes)

    report = [f"# BTC daily backtest ({SERIES})", "",
              f"Run {dt.datetime.utcnow().isoformat(timespec='minutes')}Z. Paper only. Last {days} days, "
              f"decisions at {hours_et} ET, 5 pm ET close. Buy at ask, ${stake:.0f} per trade, fee coef {fee_coef}, "
              f"edge >= {min_edge:.2f}, max {max_trades} trades per event per decision time.", ""]
    ys = [1.0 if q["result"] == "yes" else 0.0 for q in quotes]
    def brier(ps):
        pairs = [(p, y) for p, y in zip(ps, ys) if p is not None]
        return (sum((p - y) ** 2 for p, y in pairs) / len(pairs), len(pairs)) if pairs else (float("nan"), 0)
    bm, n = brier([(q["bid"] + q["ask"]) / 2 for q in quotes])
    report += ["## Accuracy (lower is better)", f"- Market mid: {bm:.4f} ({n} quotes)"]
    for name in models:
        b, n2 = brier([q[f"p_{name}"] for q in quotes])
        report.append(f"- Model {name}: {b:.4f} ({n2} quotes)")
    report.append("")

    for name in models:
        trades = []
        by_key: dict[tuple, list] = {}
        for q in quotes:
            p = q[f"p_{name}"]
            if p is None:
                continue
            won_yes = q["result"] == "yes"
            for side, price, pw, won in (("YES", q["ask"], p, won_yes), ("NO", round(1 - q["bid"], 4), 1 - p, not won_yes)):
                if not 0.02 <= price <= 0.98:
                    continue
                c = max(int(stake // price), 1)
                fee = wb.taker_fee(c, price, fee_coef)
                edge = pw - price - fee / c
                by_key.setdefault((q["event"], q["hour"]), []).append((edge, side, price, c, fee, won, pw, q))
        for key, cands in by_key.items():
            cands.sort(key=lambda x: -x[0])
            for edge, side, price, c, fee, won, pw, q in cands[:max_trades]:
                if edge < min_edge:
                    break
                trades.append(dict(event=q["event"], hour=q["hour"], ticker=q["ticker"], side=side, price=price,
                                   contracts=c, fee=fee, p_model=round(pw, 4), edge=round(edge, 4), won=won,
                                   pnl=round(c * ((1 - price) if won else -price) - fee, 2)))
        od = os.path.join(base, name)
        os.makedirs(od, exist_ok=True)
        with open(os.path.join(od, "trades.csv"), "w", newline="") as fh:
            if trades:
                w = csv.DictWriter(fh, fieldnames=list(trades[0]))
                w.writeheader()
                w.writerows(trades)
        n = len(trades)
        pnl = sum(t["pnl"] for t in trades)
        risked = sum(t["price"] * t["contracts"] + t["fee"] for t in trades)
        report += [f"## Paper trades, model {name}",
                   f"- Trades {n}, won {sum(t['won'] for t in trades)}; risked ${risked:,.2f}; fees ${sum(t['fee'] for t in trades):,.2f}",
                   f"- Profit after fees ${pnl:,.2f} ({(pnl / risked * 100 if risked else 0):.1f}%)"]
        if trades:
            random.seed(7)
            pl = [t["pnl"] for t in trades]
            bs = sorted(sum(random.choice(pl) for _ in pl) for _ in range(3000))
            report.append(f"- Luck check: 5th pct ${bs[150]:,.0f}, median ${bs[1500]:,.0f}, 95th pct ${bs[2850]:,.0f}; "
                          f"chance of a loss {sum(b < 0 for b in bs) / 30:.0f}%")
            for h in hours_et:
                sub = [t for t in trades if t["hour"] == h]
                report.append(f"- {h}:00 ET: {len(sub)} trades, P&L ${sum(t['pnl'] for t in sub):,.2f}")
            months = {}
            for t in trades:
                mo = t["event"].split("-")[1][:5]
                months[mo] = months.get(mo, 0) + t["pnl"]
            report.append("- By month: " + ", ".join(f"{k} ${v:,.0f}" for k, v in sorted(months.items())))
        report.append("")
    report += ["## Data log", "```"] + wb.LOG + ["```"]
    with open(os.path.join(base, "summary.md"), "w") as fh:
        fh.write("\n".join(report) + "\n")
    print("\n".join(report))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=180)
    ap.add_argument("--hours", default="10,14")
    ap.add_argument("--stake", type=float, default=10.0)
    ap.add_argument("--min-edge", type=float, default=0.05)
    ap.add_argument("--fee-coef", type=float, default=0.07)
    ap.add_argument("--max-trades", type=int, default=1)
    ap.add_argument("--band", type=float, default=0.03, help="only strikes within this fraction of spot")
    a = ap.parse_args()
    try:
        run(a.days, [int(x) for x in a.hours.split(",")], a.stake, a.min_edge, a.fee_coef, a.max_trades, ["iv", "rv"], a.band)
    except Exception as e:
        import traceback
        wb.log(f"FAILED: {type(e).__name__}: {e}\n{traceback.format_exc()[-1500:]}")
        base = os.path.join(os.path.dirname(__file__), "results")
        os.makedirs(base, exist_ok=True)
        with open(os.path.join(base, "summary.md"), "w") as fh:
            fh.write("# BTC backtest failed\n\n```\n" + "\n".join(wb.LOG) + "\n```\n")
