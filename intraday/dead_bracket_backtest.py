"""Backtest: afternoon "dead bracket" trades on Kalshi daily-high markets.

Paper only. Public data, no keys, no orders.

Idea: by early afternoon the temperature already observed puts a floor under the
day's high. The official high is at least the highest reading so far, so:
  - a bracket entirely below that floor can no longer win -> buy NO,
  - an "X or above" bracket already reached is certain -> buy YES.
If Kalshi still prices those at, say, 3-5 cents away from certain, buying them
earns that gap minus fees. The risk is the rare case where our floor is wrong
(bad sensor reading, rounding, station mismatch), so we track every loss.

Observations: hourly and special METARs from the Iowa Environmental Mesonet ASOS
archive. Prices: Kalshi hourly candles at the decision time.
Outputs: intraday/results/<city>/summary.md and trades.csv
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import math
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backtest"))
import weather_backtest as wb  # noqa: E402

ASOS = {"NYC": "NYC", "CHI": "MDW", "MIA": "MIA", "LAX": "LAX", "AUS": "AUS", "DEN": "DEN"}


def asos_temps(station: str, start: dt.date, end: dt.date) -> list[tuple[dt.datetime, float]]:
    """All METAR temperatures (deg F) between start and end, UTC timestamps."""
    out = []
    cur = start
    while cur <= end:  # month chunks keep responses small
        nxt = min(cur + dt.timedelta(days=31), end + dt.timedelta(days=1))
        params = {
            "station": station, "data": "tmpf", "tz": "Etc/UTC", "format": "onlycomma",
            "latlon": "no", "missing": "M", "trace": "T", "direct": "no",
            "report_type": [3, 4],
            "year1": cur.year, "month1": cur.month, "day1": cur.day,
            "year2": nxt.year, "month2": nxt.month, "day2": nxt.day,
        }
        for i in range(4):
            try:
                r = wb.SESSION.get("https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py",
                                   params=params, timeout=90)
                if r.status_code == 200:
                    break
            except Exception:
                pass
            time.sleep(3 + 3 * i)
        else:
            wb.log(f"  ASOS fetch failed for {cur}")
            cur = nxt
            continue
        rd = csv.DictReader(io.StringIO(r.text))
        for row in rd:
            v = row.get("tmpf")
            if not v or v == "M":
                continue
            try:
                t = dt.datetime.strptime(row["valid"], "%Y-%m-%d %H:%M")
                out.append((t, float(v)))
            except (ValueError, KeyError):
                pass
        cur = nxt
        time.sleep(1)
    return out


def bracket_max_value(m: dict) -> float:
    """Highest integer high that would still make this bracket win (inf if unbounded)."""
    st, lo, hi = m.get("strike_type"), m.get("floor_strike"), m.get("cap_strike")
    if st == "between":
        return hi
    if st == "less":
        return hi - 1
    return math.inf


def run(city: str, days: int, hours: list[int], stake: float, fee_coef: float,
        margin: int, max_price: float) -> None:
    cfg = wb.CITIES[city]
    outdir = os.path.join(os.path.dirname(__file__), "results", city)
    os.makedirs(outdir, exist_ok=True)
    wb.log(f"=== {city} ({cfg['series']}) dead-bracket test, decision hours {hours} LST, margin {margin} ===")

    markets = wb.list_settled_markets(cfg["series"])
    today = dt.date.today()
    first = today - dt.timedelta(days=days)
    by_event: dict[dt.date, list[dict]] = {}
    for m in markets:
        d = wb.event_date(m.get("event_ticker", ""))
        if d and first <= d < today and m.get("result") in ("yes", "no"):
            by_event.setdefault(d, []).append(m)
    wb.log(f"  events: {len(by_event)}")
    if not by_event:
        return

    obs = asos_temps(ASOS[city], min(by_event) - dt.timedelta(days=1), max(by_event) + dt.timedelta(days=1))
    wb.log(f"  ASOS readings: {len(obs)}")
    actual = wb.actual_highs(cfg["acis"], min(by_event), max(by_event))

    # check the floor logic: official high vs highest METAR of the climate day
    off = cfg["std_offset"]
    day_max: dict[dt.date, float] = {}
    for t, v in obs:
        d = (t + dt.timedelta(hours=off)).date()
        day_max[d] = max(day_max.get(d, -999), v)
    below = sum(1 for d, a in actual.items() if d in day_max and a < math.floor(day_max[d]))
    wb.log(f"  check: days where official high < floor(max METAR): {below} of {sum(1 for d in actual if d in day_max)}")

    trades, seen = [], 0
    stats = {"no_quote": 0, "empty_candle": 0, "no_price": 0}
    buckets = {"<0.90": 0, "0.90-0.95": 0, "0.95-0.98": 0, "0.98-0.99": 0, ">=0.99": 0}
    early_buckets = dict(buckets)
    for d in sorted(by_event):
        for h in hours:
            decision_utc = dt.datetime(d.year, d.month, d.day, h) - dt.timedelta(hours=off)
            start_utc = dt.datetime(d.year, d.month, d.day, 0) - dt.timedelta(hours=off)
            so_far = [v for t, v in obs if start_utc <= t <= decision_utc]
            if not so_far:
                continue
            floor_high = math.floor(max(so_far)) - margin
            ts = int(decision_utc.replace(tzinfo=dt.timezone.utc).timestamp())
            for m in by_event[d]:
                side = None
                if bracket_max_value(m) < floor_high:
                    side = "NO"
                elif m.get("strike_type") == "greater" and m.get("floor_strike") is not None \
                        and floor_high > m["floor_strike"]:
                    side = "YES"
                if not side:
                    continue
                seen += 1
                q = wb.candle_quote(cfg["series"], m["ticker"], ts)
                time.sleep(0.06)
                if not q:
                    stats["no_quote"] += 1
                    continue
                if q.get("empty"):
                    stats["empty_candle"] += 1
                    continue
                if side == "NO":
                    price = None if q.get("bid") is None else round(1 - q["bid"], 2)
                else:
                    price = q.get("ask")
                if price is None:
                    stats["no_price"] += 1
                    continue
                bk = ("<0.90" if price < 0.90 else "0.90-0.95" if price < 0.95 else "0.95-0.98" if price < 0.98
                      else "0.98-0.99" if price < 0.99 else ">=0.99")
                buckets[bk] += 1
                if h == hours[0]:
                    early_buckets[bk] += 1
                if price > max_price or price < 0.5:
                    continue
                c = max(int(stake // price), 1)
                fee = wb.taker_fee(c, price, fee_coef)
                won = (m["result"] == "no") if side == "NO" else (m["result"] == "yes")
                pnl = c * ((1 - price) if won else -price) - fee
                trades.append(dict(date=d.isoformat(), hour=h, ticker=m["ticker"], side=side,
                                   floor_high=floor_high, max_so_far=round(max(so_far), 1), price=price,
                                   contracts=c, fee=fee, won=won, pnl=round(pnl, 2),
                                   candle_volume=q.get("volume")))
        # only one trade per bracket per day: keep the earliest hour
    first_seen, uniq = set(), []
    for t in trades:
        k = t["ticker"]
        if k not in first_seen:
            first_seen.add(k)
            uniq.append(t)
    trades = uniq

    with open(os.path.join(outdir, "trades.csv"), "w", newline="") as fh:
        if trades:
            w = csv.DictWriter(fh, fieldnames=list(trades[0]))
            w.writeheader()
            w.writerows(trades)

    n = len(trades)
    losses = [t for t in trades if not t["won"]]
    pnl = sum(t["pnl"] for t in trades)
    risked = sum(t["price"] * t["contracts"] + t["fee"] for t in trades)
    fees = sum(t["fee"] for t in trades)
    days_with = len({t["date"] for t in trades})
    prices = sorted(t["price"] for t in trades)
    med = prices[len(prices) // 2] if prices else None
    wb.log(f"  quote stats: {stats}")
    wb.log(f"  price to buy the decided side, all hours: {buckets}")
    wb.log(f"  same, first decision hour only: {early_buckets}")
    lines = [
        f"# Dead-bracket backtest: {city} ({cfg['series']})",
        "",
        f"Run {dt.datetime.utcnow().isoformat(timespec='minutes')}Z. Paper only. Window {min(by_event)} to {max(by_event)}.",
        f"Decision hours (local standard time): {hours}. Floor = floor(max METAR so far) - {margin}. "
        f"Buy only if price <= {max_price:.2f}. ${stake:.0f} per trade, fee coef {fee_coef}.",
        "",
        f"- Brackets already decided at decision time: {seen}",
        f"- Of those still priced at or below {max_price:.2f} (tradeable): {n} on {days_with} days",
        f"- Median price paid: {med}",
        f"- Losses (floor was wrong): {len(losses)}",
        f"- Money risked: ${risked:,.2f}, fees ${fees:,.2f}",
        f"- Profit after fees: ${pnl:,.2f} ({(pnl / risked * 100 if risked else 0):.2f}% per trade cycle)",
        f"- Average profit per trade: ${(pnl / n if n else 0):.3f}",
        "",
        "## Losing trades",
    ]
    for t in losses[:30]:
        lines.append(f"- {t['date']} {t['hour']}:00 {t['ticker']} {t['side']} at {t['price']} "
                     f"(max so far {t['max_so_far']}) -> lost ${-t['pnl']:.2f}")
    lines += ["", "## Data log", "```"] + wb.LOG + ["```"]
    with open(os.path.join(outdir, "summary.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines[:16]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--city", default="NYC", choices=sorted(wb.CITIES))
    ap.add_argument("--days", type=int, default=365)
    ap.add_argument("--hours", default="12,14,16")
    ap.add_argument("--stake", type=float, default=10.0)
    ap.add_argument("--fee-coef", type=float, default=0.07)
    ap.add_argument("--margin", type=int, default=0)
    ap.add_argument("--max-price", type=float, default=0.98)
    a = ap.parse_args()
    try:
        run(a.city, a.days, [int(x) for x in a.hours.split(",")], a.stake, a.fee_coef, a.margin, a.max_price)
    except Exception as e:
        wb.log(f"FAILED: {type(e).__name__}: {e}")
        outdir = os.path.join(os.path.dirname(__file__), "results", a.city)
        os.makedirs(outdir, exist_ok=True)
        with open(os.path.join(outdir, "summary.md"), "w") as fh:
            fh.write("# Dead-bracket backtest failed\n\n```\n" + "\n".join(wb.LOG) + "\n```\n")
