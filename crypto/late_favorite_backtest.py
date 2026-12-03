"""Backtest: buy the "almost certain" side of short Bitcoin markets late in the window.

Idea (from a tweet): on Kalshi's 15-minute and hourly BTC markets, wait until one side
is ~80% likely (trades ~80c) near the close, buy it, and collect the last 20c.

Paper only. Public data, no keys, no orders.

For every settled market in the period:
  1. Pull 1-minute Kalshi candles for the last N minutes before close.
  2. At each checkpoint (e.g. 10, 5, 2 minutes left) read the YES ask and the NO ask
     (NO ask = 1 - YES bid). We always pay the ask, like a real market order.
  3. Record which side won.
Then:
  * Calibration: for each price band and checkpoint, how often did that side win,
    versus the break-even win rate (price + fee)?
  * Strategy "buy at ~80c": every time a side's ask is 77-83c at a checkpoint, buy $10.
  * Strategy "first touch": first minute in the final window a side's ask reaches 80-85c.
Outputs crypto/results/late_favorite/<SERIES>/summary.md, quotes.csv.gz, trades.csv
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import gzip
import os
import random
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backtest"))
import weather_backtest as wb  # noqa: E402
import btc_backtest as bb  # noqa: E402

PRESETS = {
    # series: (checkpoints in minutes-left, first-touch window minutes)
    "KXBTC15M": ([1, 2, 3, 5, 8, 10], 10),
    "KXBTCD": ([2, 5, 10, 15, 20, 30], 30),
}


def minute_candles(series: str, ticker: str, close_ts: int, minutes: int) -> list[tuple[int, float | None, float | None]] | None:
    params = {"start_ts": close_ts - (minutes + 6) * 60, "end_ts": close_ts, "period_interval": 1}
    for p in (f"/series/{series}/markets/{ticker}/candlesticks", f"/historical/markets/{ticker}/candlesticks"):
        res = wb.kalshi(p, params)
        if not res or "__error__" in res:
            continue
        out = []
        for c in res.get("candlesticks") or []:
            end = c.get("end_period_ts")
            if end is None:
                continue
            yb, ya = c.get("yes_bid") or {}, c.get("yes_ask") or {}
            bid = wb.to_dollars(wb.pick(yb, "close_dollars", "close")) if isinstance(yb, dict) else wb.to_dollars(yb)
            ask = wb.to_dollars(wb.pick(ya, "close_dollars", "close")) if isinstance(ya, dict) else wb.to_dollars(ya)
            out.append((int(end), bid, ask))
        out.sort()
        return out
    return None


def quote_at(cs, ts: int, max_stale: int = 180):
    best = None
    for end, bid, ask in cs:
        if end <= ts:
            if bid is not None or ask is not None:
                best = (end, bid, ask)
        else:
            break
    if best is None or ts - best[0] > max_stale:
        return None
    return best


def fee_per_order(price: float, stake: float, coef: float) -> tuple[int, float]:
    c = max(int(stake // price), 1)
    return c, wb.taker_fee(c, price, coef)


def summarize(trades: list[dict], label: str) -> list[str]:
    if not trades:
        return [f"- {label}: no trades"]
    n = len(trades)
    w = sum(t["won"] for t in trades)
    risked = sum(t["cost"] for t in trades)
    pnl = sum(t["pnl"] for t in trades)
    avg_p = sum(t["price"] for t in trades) / n
    fee_c = sum(t["fee"] for t in trades) / sum(t["contracts"] for t in trades)
    lines = [f"- {label}: {n} trades, won {w} ({w / n:.1%}); avg price {avg_p * 100:.1f}c, "
             f"break-even win rate {(avg_p + fee_c):.1%}; risked ${risked:,.0f}, P&L ${pnl:,.2f} "
             f"({pnl / risked * 100:+.1f}% of money risked)"]
    random.seed(7)
    pl = [t["pnl"] for t in trades]
    bs = sorted(sum(random.choice(pl) for _ in pl) for _ in range(2000))
    lines.append(f"  - Luck check: 5th pct ${bs[100]:,.0f}, median ${bs[1000]:,.0f}, 95th pct ${bs[1900]:,.0f}; "
                 f"chance of a loss {sum(b < 0 for b in bs) / 20:.0f}%")
    ts = sorted(trades, key=lambda t: t["close"])
    h = len(ts) // 2
    for nm, part in (("first half", ts[:h]), ("second half", ts[h:])):
        if part:
            r = sum(t["cost"] for t in part)
            lines.append(f"  - {nm} ({part[0]['close'][:10]} to {part[-1]['close'][:10]}): {len(part)} trades, "
                         f"win {sum(t['won'] for t in part) / len(part):.1%}, P&L ${sum(t['pnl'] for t in part):,.2f} "
                         f"({sum(t['pnl'] for t in part) / r * 100:+.1f}%)")
    eq = peak = dd = 0.0
    streak = worst = 0
    for t in ts:
        eq += t["pnl"]
        peak = max(peak, eq)
        dd = min(dd, eq - peak)
        streak = streak + 1 if not t["won"] else 0
        worst = max(worst, streak)
    lines.append(f"  - Worst drawdown ${dd:,.2f}; longest losing streak {worst}")
    months: dict[str, float] = {}
    for t in ts:
        months[t["close"][:7]] = months.get(t["close"][:7], 0) + t["pnl"]
    lines.append("  - By month: " + ", ".join(f"{k} ${v:,.0f}" for k, v in sorted(months.items())))
    return lines


def run(series: str, days: int, stake: float, coef: float, max_markets: int, budget_min: float,
        strike_band: float, skip_days: int = 0) -> None:
    checks, window = PRESETS[series]
    t0 = time.time()
    wb.log(f"=== Late-favorite backtest {series}, last {days} days, checkpoints {checks} min left ===")
    s = wb.kalshi(f"/series/{series}")
    if s and "__error__" not in s:
        si = s.get("series", s)
        wb.log(f"  series: {si.get('title')} | fee {si.get('fee_type')} x{si.get('fee_multiplier')}")
    now = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=skip_days)
    first = now - dt.timedelta(days=days)
    wb.log(f"  window {first.date()} to {now.date()}")
    ms = wb.list_settled_markets(series, {"min_close_ts": int(first.timestamp())})
    keep = []
    for m in ms:
        ct = m.get("close_time") or m.get("expiration_time")
        if not ct or m.get("result") not in ("yes", "no"):
            continue
        c = dt.datetime.fromisoformat(ct.replace("Z", "+00:00"))
        if c < first or c > now:
            continue
        m["_close"] = c
        keep.append(m)
    wb.log(f"  settled markets in window: {len(keep)}")
    if keep:
        ex = keep[0]
        wb.log("  example market: " + str({k: ex.get(k) for k in ("ticker", "event_ticker", "strike_type", "floor_strike",
                                                                    "cap_strike", "expiration_value", "result", "close_time")}))

    if series == "KXBTCD" and keep:
        # Hourly ladders have dozens of strikes; only ones near the final price can be 60-95c late.
        px = bb.coinbase_hourly(min(m["_close"] for m in keep) - dt.timedelta(hours=2), now)
        pk = sorted(px)
        kept2, nref = [], 0
        for m in keep:
            ref = None
            try:
                ref = float(m.get("expiration_value") or "nan")
            except ValueError:
                ref = None
            if ref is None or ref != ref:
                ref = bb.last_at_or_before(px, pk, int(m["_close"].timestamp()) - 3600)
                nref += 1
            k = m.get("floor_strike") if m.get("floor_strike") is not None else m.get("cap_strike")
            if ref and k is not None and abs(float(k) / ref - 1) <= strike_band:
                kept2.append(m)
        wb.log(f"  strikes within {strike_band:.1%} of final price: {len(kept2)} (coinbase used as reference {nref}x)")
        hours: dict[str, int] = {}
        for m in kept2:
            hr = m["_close"].astimezone(bb.ET).strftime("%H")
            hours[hr] = hours.get(hr, 0) + 1
        wb.log(f"  by close hour ET: {dict(sorted(hours.items()))}")
        keep = kept2
    keep.sort(key=lambda m: m["_close"])
    if len(keep) > max_markets:
        step = len(keep) / max_markets
        keep = [keep[int(i * step)] for i in range(max_markets)]
        wb.log(f"  sampled evenly down to {len(keep)} markets")
    random.Random(11).shuffle(keep)  # so a time-budget stop still leaves an even sample

    rows = []
    paths = {}
    fetched = empty = 0
    for i, m in enumerate(keep):
        if (time.time() - t0) / 60 > budget_min:
            wb.log(f"  time budget hit after {i} markets; analysing what we have")
            break
        close_ts = int(m["_close"].timestamp())
        cs = minute_candles(series, m["ticker"], close_ts, max(max(checks), window))
        fetched += 1
        time.sleep(0.04)
        if not cs:
            empty += 1
            continue
        won_yes = m["result"] == "yes"
        for mins in range(1, max(max(checks), window) + 1):
            q = quote_at(cs, close_ts - mins * 60)
            if not q:
                continue
            _, bid, ask = q
            rows.append(dict(ticker=m["ticker"], close=m["_close"].isoformat(timespec="minutes"), mins_left=mins,
                             yes_bid=bid, yes_ask=ask, result=m["result"]))
        if i % 1000 == 0:
            wb.log(f"  {i}/{len(keep)} markets, {len(rows)} minute quotes, {(time.time() - t0) / 60:.0f} min elapsed")
    wb.log(f"  candle requests {fetched}, empty {empty}, minute quotes {len(rows)}")

    base = os.path.join(os.path.dirname(__file__), "results", "late_favorite", series + (f"_skip{skip_days}" if skip_days else ""))
    os.makedirs(base, exist_ok=True)
    with gzip.open(os.path.join(base, "quotes.csv.gz"), "wt", newline="") as fh:
        if rows:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)

    # each row -> the two buyable sides
    def sides(r):
        out = []
        if r["yes_ask"] is not None and 0 < r["yes_ask"] < 1:
            out.append(("YES", r["yes_ask"], r["result"] == "yes"))
        if r["yes_bid"] is not None and 0 < r["yes_bid"] < 1:
            out.append(("NO", round(1 - r["yes_bid"], 4), r["result"] == "no"))
        return out

    def trade(r, side, price, won):
        c, fee = fee_per_order(price, stake, coef)
        cost = c * price + fee
        return dict(ticker=r["ticker"], close=r["close"], mins_left=r["mins_left"], side=side, price=price,
                    contracts=c, fee=fee, cost=round(cost, 2), won=won,
                    pnl=round(c * ((1 - price) if won else -price) - fee, 2))

    report = [f"# Late-favorite backtest: {series}", "",
              f"Run {dt.datetime.utcnow().isoformat(timespec='minutes')}Z. Paper only. Last {days} days. "
              f"Buy at the ask (NO ask = 1 - YES bid), ${stake:.0f} per trade, Kalshi taker fee {coef} x C x P x (1-P) "
              f"rounded up per order. Markets analysed: {fetched - empty}.", "",
              "## How often does the favorite win? (calibration)",
              "Each row: every market where a side's ask was in that band at that checkpoint. "
              "Edge = win rate minus break-even (price + fee per contract). Positive edge = money.", "",
              "| Min left | Price band | Trades | Win rate | Break-even | Edge | P&L per $100 risked |",
              "|---|---|---|---|---|---|---|"]
    bands = [(0.60, 0.70), (0.70, 0.75), (0.75, 0.80), (0.80, 0.85), (0.85, 0.90), (0.90, 0.95), (0.95, 0.99)]
    by_chk = {c: [r for r in rows if r["mins_left"] == c] for c in checks}
    for c in checks:
        for lo, hi in bands:
            ts = [trade(r, sd, p, w) for r in by_chk[c] for sd, p, w in sides(r) if lo <= p < hi]
            if not ts:
                continue
            n = len(ts)
            wr = sum(t["won"] for t in ts) / n
            be = sum(t["price"] for t in ts) / n + sum(t["fee"] for t in ts) / sum(t["contracts"] for t in ts)
            roi = sum(t["pnl"] for t in ts) / sum(t["cost"] for t in ts) * 100
            report.append(f"| {c} | {lo * 100:.0f}-{hi * 100 - 1:.0f}c | {n} | {wr:.1%} | {be:.1%} | "
                          f"{(wr - be) * 100:+.1f} pts | ${roi:+.1f} |")
    report.append("")

    report.append("## Strategy: buy whenever a side is at ~80c (77-83c ask)")
    all_trades = []
    for c in checks:
        ts = [trade(r, sd, p, w) for r in by_chk[c] for sd, p, w in sides(r) if 0.77 <= p <= 0.83]
        report += summarize(ts, f"{c} min left")
        for t in ts:
            t["strategy"] = f"at80_{c}m"
        all_trades += ts
    report.append("")

    report.append("## Strategy: never buy below 60c (buy the favorite whenever its ask is 60-95c)")
    for c in checks:
        ts = [trade(r, sd, p, w) for r in by_chk[c] for sd, p, w in sides(r) if 0.60 <= p <= 0.95]
        report += summarize(ts, f"{c} min left")
        for t in ts:
            t["strategy"] = f"floor60_{c}m"
        all_trades += ts
    report.append("")

    report.append(f"## Strategy: first time a side's ask hits 80-85c in the last {window} minutes (one trade per market)")
    per_mkt: dict[str, list] = {}
    for r in rows:
        if r["mins_left"] <= window:
            per_mkt.setdefault(r["ticker"], []).append(r)
    ft = []
    for tk, rs in per_mkt.items():
        rs.sort(key=lambda r: -r["mins_left"])
        done = False
        for r in rs:
            for sd, p, w in sides(r):
                if 0.80 <= p <= 0.85:
                    t = trade(r, sd, p, w)
                    t["strategy"] = "first_touch"
                    ft.append(t)
                    done = True
                    break
            if done:
                break
    report += summarize(ft, "first touch")
    if ft:
        mins = {}
        for t in ft:
            mins.setdefault(t["mins_left"], []).append(t)
        report.append("  - By minutes left at entry: " + ", ".join(
            f"{k}m: {len(v)} trades, win {sum(t['won'] for t in v) / len(v):.0%}, ${sum(t['pnl'] for t in v):,.0f}"
            for k, v in sorted(mins.items())))
    all_trades += ft
    report.append("")

    with open(os.path.join(base, "trades.csv"), "w", newline="") as fh:
        if all_trades:
            w = csv.DictWriter(fh, fieldnames=list(all_trades[0]))
            w.writeheader()
            w.writerows(all_trades)
    report += ["## Data log", "```"] + wb.LOG + ["```"]
    with open(os.path.join(base, "summary.md"), "w") as fh:
        fh.write("\n".join(report) + "\n")
    print("\n".join(report))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--series", default="KXBTC15M", choices=list(PRESETS))
    ap.add_argument("--days", type=int, default=180)
    ap.add_argument("--stake", type=float, default=10.0)
    ap.add_argument("--fee-coef", type=float, default=0.07)
    ap.add_argument("--max-markets", type=int, default=20000)
    ap.add_argument("--budget-min", type=float, default=95.0, help="stop fetching after this many minutes")
    ap.add_argument("--skip-days", type=int, default=0, help="end the window this many days ago (out-of-sample)")
    ap.add_argument("--strike-band", type=float, default=0.01, help="KXBTCD: strikes within this fraction of final price")
    a = ap.parse_args()
    try:
        run(a.series, a.days, a.stake, a.fee_coef, a.max_markets, a.budget_min, a.strike_band, a.skip_days)
    except Exception as e:
        import traceback
        wb.log(f"FAILED: {type(e).__name__}: {e}\n{traceback.format_exc()[-1500:]}")
        base = os.path.join(os.path.dirname(__file__), "results", "late_favorite", a.series)
        os.makedirs(base, exist_ok=True)
        with open(os.path.join(base, "summary.md"), "w") as fh:
            fh.write("# Late-favorite backtest failed\n\n```\n" + "\n".join(wb.LOG) + "\n```\n")
