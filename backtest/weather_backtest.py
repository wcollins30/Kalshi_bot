"""Backtest: Kalshi daily high temperature markets vs a simple forecast model.

Paper only. Reads public data, places no orders, needs no keys.

For each settled event (one day, one city):
  1. Forecast the day's high from weather-model runs made ~24h earlier
     (Open-Meteo "previous runs" API, so no peeking at later data).
  2. Correct bias and estimate spread from that city's own past forecast errors
     (walk-forward: only days before the event are used).
  3. Turn that into a probability for each Kalshi temperature bracket.
  4. Compare with Kalshi's ask price at the decision time (from hourly candles).
  5. Paper-buy YES or NO when our edge beats the taker fee plus a margin.
  6. Score with the market's actual result.

Outputs go to backtest/results/<city>/.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import math
import os
import sys
import time
from statistics import mean, pstdev

import requests

KALSHI_BASES = [
    "https://external-api.kalshi.com/trade-api/v2",
    "https://api.elections.kalshi.com/trade-api/v2",
]

CITIES = {
    # series, ACIS station id, lat, lon, UTC offset of local STANDARD time
    "NYC": dict(series="KXHIGHNY", acis="NYC", lat=40.7789, lon=-73.9692, std_offset=-5),
    "CHI": dict(series="KXHIGHCHI", acis="MDW", lat=41.7868, lon=-87.7522, std_offset=-6),
    "MIA": dict(series="KXHIGHMIA", acis="MIA", lat=25.7959, lon=-80.2870, std_offset=-5),
    "LAX": dict(series="KXHIGHLAX", acis="LAX", lat=33.9382, lon=-118.3866, std_offset=-8),
    "AUS": dict(series="KXHIGHAUS", acis="AUS", lat=30.1945, lon=-97.6699, std_offset=-6),
    "DEN": dict(series="KXHIGHDEN", acis="DEN", lat=39.8466, lon=-104.6562, std_offset=-7),
}

MODELS = ["gfs_seamless", "ecmwf_ifs025", "icon_seamless", "gem_seamless"]

SESSION = requests.Session()
SESSION.headers["User-Agent"] = "kalshi-paper-backtest/0.1 (research, no trading)"

LOG: list[str] = []


def log(msg: str) -> None:
    print(msg, flush=True)
    LOG.append(msg)


def get_json(url: str, params: dict | None = None, tries: int = 4) -> dict | None:
    for i in range(tries):
        try:
            r = SESSION.get(url, params=params, timeout=30)
            if r.status_code == 429:
                time.sleep(2 + 2 * i)
                continue
            if r.status_code >= 400:
                return {"__error__": r.status_code, "__text__": r.text[:300]}
            return r.json()
        except Exception as e:  # network hiccup
            if i == tries - 1:
                return {"__error__": "exception", "__text__": str(e)[:300]}
            time.sleep(1 + i)
    return None


def kalshi(path: str, params: dict | None = None) -> dict | None:
    last = None
    for base in KALSHI_BASES:
        res = get_json(base + path, params)
        if res is not None and "__error__" not in res:
            return res
        last = res
    return last


# ---------------------------------------------------------------- Kalshi data

def to_dollars(v):
    """Kalshi has used cents (int) and dollar strings; return dollars as float."""
    if v is None or v == "":
        return None
    try:
        x = float(v)
    except (TypeError, ValueError):
        return None
    return x / 100.0 if x > 1.0 else x


def pick(d: dict, *keys):
    for k in keys:
        if k in d and d[k] not in (None, ""):
            return d[k]
    return None


def list_settled_markets(series: str, extra: dict | None = None) -> list[dict]:
    out: list[dict] = []
    for path in ("/markets", "/historical/markets"):
        cursor = None
        n_path = 0
        while True:
            params = {"series_ticker": series, "status": "settled", "limit": 1000}
            if path == "/historical/markets":
                params.pop("status")
            if extra:
                params.update(extra)
            if cursor:
                params["cursor"] = cursor
            res = kalshi(path, params)
            if (not res or "__error__" in res) and extra and not cursor:
                log(f"  {path}: filter not accepted, retrying without it")
                extra = None
                params = {k: v for k, v in params.items() if k not in ("min_close_ts", "max_close_ts")}
                res = kalshi(path, params)
            if not res or "__error__" in res:
                log(f"  {path}: {res.get('__error__') if res else 'no response'} {res.get('__text__', '') if res else ''}")
                break
            ms = res.get("markets", [])
            out.extend(ms)
            n_path += len(ms)
            cursor = res.get("cursor")
            if not cursor or not ms:
                break
        log(f"  {path}: {n_path} markets")
    # de-duplicate by ticker
    seen, uniq = set(), []
    for m in out:
        t = m.get("ticker")
        if t and t not in seen:
            seen.add(t)
            uniq.append(m)
    return uniq


def event_date(event_ticker: str) -> dt.date | None:
    # e.g. KXHIGHNY-26DEC03 -> 2026-12-03
    try:
        code = event_ticker.split("-")[1]
        return dt.datetime.strptime(code, "%y%b%d").date()
    except Exception:
        return None


def candle_quote(series: str, ticker: str, ts: int) -> dict | None:
    """Return yes_bid / yes_ask (dollars) from the hourly candle ending at or before ts."""
    params = {"start_ts": ts - 6 * 3600, "end_ts": ts, "period_interval": 60}
    paths = [
        f"/series/{series}/markets/{ticker}/candlesticks",
        f"/historical/markets/{ticker}/candlesticks",
    ]
    for p in paths:
        res = kalshi(p, params)
        if not res or "__error__" in res:
            continue
        cs = res.get("candlesticks") or []
        cs = [c for c in cs if (c.get("end_period_ts") or 0) <= ts]
        if not cs:
            return {"empty": True}
        c = cs[-1]
        yb = c.get("yes_bid") or {}
        ya = c.get("yes_ask") or {}
        bid = to_dollars(pick(yb, "close_dollars", "close")) if isinstance(yb, dict) else to_dollars(yb)
        ask = to_dollars(pick(ya, "close_dollars", "close")) if isinstance(ya, dict) else to_dollars(ya)
        vol = pick(c, "volume_fp", "volume") or 0
        return {"bid": bid, "ask": ask, "volume": float(vol), "candle_end": c.get("end_period_ts"), "path": p}
    return None


# ---------------------------------------------------------------- weather data

def actual_highs(acis_sid: str, start: dt.date, end: dt.date) -> dict[dt.date, int]:
    url = "https://data.rcc-acis.org/StnData"
    body = {"sid": acis_sid, "sdate": start.isoformat(), "edate": end.isoformat(), "elems": [{"name": "maxt"}]}
    r = SESSION.post(url, json=body, timeout=60)
    r.raise_for_status()
    out = {}
    for d, v in r.json().get("data", []):
        try:
            out[dt.date.fromisoformat(d)] = int(float(v))
        except (TypeError, ValueError):
            pass  # "M" missing, "T" trace etc.
    return out


def forecast_highs(lat: float, lon: float, std_offset: int, start: dt.date, end: dt.date, lead: int = 1) -> dict[dt.date, dict]:
    """Daily max of hourly temperature forecast made ~1 day earlier, per model.

    Uses the NWS climate day (local standard time midnight to midnight).
    """
    url = "https://previous-runs-api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": f"temperature_2m_previous_day{lead}",
        "temperature_unit": "fahrenheit",
        "timezone": "GMT",
        "start_date": (start - dt.timedelta(days=1)).isoformat(),
        "end_date": (end + dt.timedelta(days=1)).isoformat(),
        "models": ",".join(MODELS),
    }
    res = get_json(url, params)
    if not res or "__error__" in res:
        raise RuntimeError(f"open-meteo previous runs failed: {res}")
    h = res["hourly"]
    times = [dt.datetime.fromisoformat(t) for t in h["time"]]
    per_model = {}
    for m in MODELS:
        key = f"temperature_2m_previous_day{lead}_{m}"
        if key not in h and len(MODELS) == 1:
            key = f"temperature_2m_previous_day{lead}"
        if key in h:
            per_model[m] = h[key]
    log(f"  forecast models returned: {list(per_model)}")
    out: dict[dt.date, dict] = {}
    for i, t in enumerate(times):
        local_std = t + dt.timedelta(hours=std_offset)
        d = local_std.date()
        for m, vals in per_model.items():
            v = vals[i]
            if v is None:
                continue
            rec = out.setdefault(d, {})
            rec[m] = max(rec.get(m, -999.0), v)
    # require a full day: keep only days fully inside the window
    return {d: v for d, v in out.items() if start <= d <= end}


# ---------------------------------------------------------------- model

def norm_cdf(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def bracket_prob(m: dict, mu: float, sd: float) -> float | None:
    st = m.get("strike_type")
    lo, hi = m.get("floor_strike"), m.get("cap_strike")
    if st == "between" and lo is not None and hi is not None:
        return norm_cdf((hi + 0.5 - mu) / sd) - norm_cdf((lo - 0.5 - mu) / sd)
    if st == "greater" and lo is not None:
        return 1.0 - norm_cdf((lo + 0.5 - mu) / sd)
    if st == "less" and hi is not None:
        return norm_cdf((hi - 0.5 - mu) / sd)
    return None


def bracket_contains(m: dict, v: int) -> bool | None:
    st = m.get("strike_type")
    lo, hi = m.get("floor_strike"), m.get("cap_strike")
    if st == "between":
        return lo <= v <= hi
    if st == "greater":
        return v > lo
    if st == "less":
        return v < hi
    return None


def taker_fee(contracts: int, price: float, coef: float) -> float:
    raw = coef * contracts * price * (1 - price)
    return math.ceil(raw * 100 - 1e-9) / 100.0


# ---------------------------------------------------------------- main

def run(city: str, days: int, decision_hour_local: int, stake: float, min_edge: float,
        fee_coef: float, window: int, min_hist: int, max_trades_per_event: int, day_offset: int = 0, lead: int = 1) -> None:
    cfg = CITIES[city]
    tag = city if day_offset == 0 and decision_hour_local == 7 and lead == 1 else f"{city}_d{day_offset}_h{decision_hour_local}"
    if lead != 1:
        tag += f"_L{lead}"
    outdir = os.path.join(os.path.dirname(__file__), "results", tag)
    os.makedirs(outdir, exist_ok=True)
    log(f"=== {city} ({cfg['series']}) ===")

    series_info = kalshi(f"/series/{cfg['series']}")
    if series_info and "__error__" not in series_info:
        s = series_info.get("series", series_info)
        log("  series title: " + str(s.get("title")))
        log("  settlement sources: " + json.dumps(s.get("settlement_sources"))[:400])
        log("  fee type / multiplier: " + str(s.get("fee_type")) + " / " + str(s.get("fee_multiplier")))
    else:
        log(f"  series lookup failed: {series_info}")

    markets = list_settled_markets(cfg["series"])
    today = dt.date.today()
    first_day = today - dt.timedelta(days=days)
    by_event: dict[dt.date, list[dict]] = {}
    for m in markets:
        d = event_date(m.get("event_ticker", ""))
        if d and first_day <= d < today and m.get("result") in ("yes", "no"):
            by_event.setdefault(d, []).append(m)
    log(f"  settled events in window: {len(by_event)} (markets {sum(len(v) for v in by_event.values())})")
    if not by_event:
        log("  nothing to test")
        return

    # history needs extra days before the window for the walk-forward error stats
    hist_start = min(by_event) - dt.timedelta(days=window + 5)
    hist_end = max(by_event)
    actual = actual_highs(cfg["acis"], hist_start, hist_end)
    log(f"  actual highs: {len(actual)} days from ACIS station {cfg['acis']}")
    fc = forecast_highs(cfg["lat"], cfg["lon"], cfg["std_offset"], hist_start, hist_end, lead)
    log(f"  forecast highs: {len(fc)} days")

    def fc_mean(d):
        v = fc.get(d)
        return mean(v.values()) if v else None

    # sanity check: does the official high land in the bracket Kalshi settled YES?
    agree = disagree = 0
    for d, ms in by_event.items():
        a = actual.get(d)
        if a is None:
            continue
        for m in ms:
            c = bracket_contains(m, a)
            if c is None:
                continue
            if c == (m["result"] == "yes"):
                agree += 1
            else:
                disagree += 1
    log(f"  sanity: station high vs Kalshi results agree {agree}, disagree {disagree}")

    rows, trades = [], []
    for d in sorted(by_event):
        f = fc_mean(d)
        if f is None:
            continue
        # walk-forward residuals from days strictly before d
        res = []
        for k in range(1, window + 1):
            dd = d - dt.timedelta(days=k)
            if dd in actual and fc_mean(dd) is not None:
                res.append(actual[dd] - fc_mean(dd))
        if len(res) < min_hist:
            continue
        bias = mean(res)
        sd = max(pstdev(res), 1.0)
        mu = f + bias

        # decision time: event day at decision_hour_local (local standard time)
        dd0 = d + dt.timedelta(days=day_offset)
        decision = dt.datetime(dd0.year, dd0.month, dd0.day, decision_hour_local, tzinfo=dt.timezone.utc) \
            - dt.timedelta(hours=cfg["std_offset"])
        ts = int(decision.timestamp())

        cands = []
        for m in by_event[d]:
            p = bracket_prob(m, mu, sd)
            if p is None:
                continue
            q = candle_quote(cfg["series"], m["ticker"], ts)
            time.sleep(0.06)
            bid = q.get("bid") if q else None
            ask = q.get("ask") if q else None
            won_yes = m["result"] == "yes"
            row = dict(date=d.isoformat(), ticker=m["ticker"], strike_type=m.get("strike_type"),
                       floor=m.get("floor_strike"), cap=m.get("cap_strike"), forecast=round(f, 2),
                       mu=round(mu, 2), sd=round(sd, 2), p_model=round(p, 4), yes_bid=bid, yes_ask=ask,
                       result=m["result"], actual=actual.get(d))
            rows.append(row)
            # YES side
            if ask is not None and 0.01 <= ask <= 0.99:
                c = max(int(stake // ask), 1)
                fee = taker_fee(c, ask, fee_coef)
                edge = p - ask - fee / c
                cands.append((edge, "YES", ask, c, fee, won_yes, p, m))
            # NO side (buy NO at 1 - yes_bid)
            if bid is not None and 0.01 <= bid <= 0.99:
                no_price = 1 - bid
                c = max(int(stake // no_price), 1)
                fee = taker_fee(c, no_price, fee_coef)
                edge = (1 - p) - no_price - fee / c
                cands.append((edge, "NO", no_price, c, fee, not won_yes, p, m))
        cands.sort(key=lambda x: -x[0])
        for edge, side, price, c, fee, won, p, m in cands[:max_trades_per_event]:
            if edge < min_edge:
                break
            pnl = c * ((1 - price) if won else -price) - fee
            trades.append(dict(date=d.isoformat(), ticker=m["ticker"], side=side, price=round(price, 2),
                               contracts=c, cost=round(c * price + fee, 2), fee=fee,
                               p_model=round(p if side == "YES" else 1 - p, 4), edge=round(edge, 4),
                               won=won, pnl=round(pnl, 2)))

    # ---- write files
    with open(os.path.join(outdir, "brackets.csv"), "w", newline="") as fh:
        if rows:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    with open(os.path.join(outdir, "trades.csv"), "w", newline="") as fh:
        fields = ["date", "ticker", "side", "price", "contracts", "cost", "fee", "p_model", "edge", "won", "pnl"]
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(trades)

    # ---- scoring
    priced = [r for r in rows if r["yes_bid"] is not None and r["yes_ask"] is not None and r["yes_ask"] > 0]
    def brier(ps, ys):
        return sum((p - y) ** 2 for p, y in zip(ps, ys)) / len(ps) if ps else float("nan")
    ys = [1.0 if r["result"] == "yes" else 0.0 for r in priced]
    b_model = brier([r["p_model"] for r in priced], ys)
    b_market = brier([(r["yes_bid"] + r["yes_ask"]) / 2 for r in priced], ys)
    blend = brier([0.5 * r["p_model"] + 0.5 * (r["yes_bid"] + r["yes_ask"]) / 2 for r in priced], ys)

    n = len(trades)
    wins = sum(1 for t in trades if t["won"])
    risked = sum(t["cost"] for t in trades)
    pnl = sum(t["pnl"] for t in trades)
    fees = sum(t["fee"] for t in trades)
    by_side = {}
    for t in trades:
        s = by_side.setdefault(t["side"], [0, 0, 0.0, 0.0])
        s[0] += 1
        s[1] += int(t["won"])
        s[2] += t["pnl"]
        s[3] += t["cost"]
    # by month
    by_month = {}
    for t in trades:
        k = t["date"][:7]
        s = by_month.setdefault(k, [0, 0.0, 0.0])
        s[0] += 1
        s[1] += t["pnl"]
        s[2] += t["cost"]
    # bootstrap-free rough check: share of profitable months
    lines = [
        f"# Backtest: {city} daily high ({cfg['series']})",
        "",
        f"Run: {dt.datetime.utcnow().isoformat(timespec='minutes')}Z. Paper only.",
        f"Window: {min(by_event)} to {max(by_event)} ({len(by_event)} days with settled markets).",
        f"Decision time: {decision_hour_local}:00 local standard time, {abs(day_offset)} day(s) {'before' if day_offset < 0 else 'after' if day_offset > 0 else 'on'} the day. Forecast: models' run ~{24*lead}h earlier ({', '.join(MODELS)}), "
        f"bias and spread from the prior {window} days of errors.",
        f"Rules: ${stake:.0f} per trade, taker fee coef {fee_coef}, buy at ask, need edge >= {min_edge:.2f}/contract after fee, "
        f"max {max_trades_per_event} trades per day.",
        "",
        "## Accuracy on every bracket (lower is better)",
        f"- Brackets with a quote: {len(priced)}",
        f"- Model Brier score: {b_model:.4f}",
        f"- Market (mid price) Brier score: {b_market:.4f}",
        f"- 50/50 blend of model and market: {blend:.4f}",
        "",
        "## Paper trades",
        f"- Trades: {n}, won {wins} ({(wins / n * 100 if n else 0):.0f}%)",
        f"- Money risked: ${risked:,.2f}; fees ${fees:,.2f}",
        f"- Profit after fees: ${pnl:,.2f} ({(pnl / risked * 100 if risked else 0):.1f}% of money risked)",
    ]
    for s, v in sorted(by_side.items()):
        lines.append(f"- {s}: {v[0]} trades, won {v[1]}, P&L ${v[2]:,.2f} on ${v[3]:,.2f}")
    if trades:
        import random
        random.seed(7)
        pl = [t["pnl"] for t in trades]
        bs = sorted(sum(random.choice(pl) for _ in pl) for _ in range(3000))
        lines.append(f"- Luck check (resampling trades 3,000x): 5th pct ${bs[150]:,.0f}, median ${bs[1500]:,.0f}, "
                     f"95th pct ${bs[2850]:,.0f}; chance of a loss {sum(b < 0 for b in bs) / 30:.0f}%")
        lines.append(f"- Top 10 trades made ${sum(sorted(pl)[-10:]):,.2f} of the total")
    lines += ["", "## By month", "| Month | Trades | P&L | Risked |", "|---|---|---|---|"]
    for k, v in sorted(by_month.items()):
        lines.append(f"| {k} | {v[0]} | ${v[1]:,.2f} | ${v[2]:,.2f} |")
    lines += ["", "## Data log", "```"] + LOG + ["```"]
    with open(os.path.join(outdir, "summary.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    log("\n".join(lines[:22]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--city", default="NYC", choices=sorted(CITIES))
    ap.add_argument("--days", type=int, default=365)
    ap.add_argument("--decision-hour", type=int, default=7, help="local standard time on the event day")
    ap.add_argument("--stake", type=float, default=10.0)
    ap.add_argument("--min-edge", type=float, default=0.05)
    ap.add_argument("--fee-coef", type=float, default=0.07)
    ap.add_argument("--window", type=int, default=45)
    ap.add_argument("--min-hist", type=int, default=20)
    ap.add_argument("--max-trades", type=int, default=2)
    ap.add_argument("--lead", type=int, default=1, help="forecast made N days earlier (1 or 2)")
    ap.add_argument("--day-offset", type=int, default=0, help="-1 = decide the evening before")
    a = ap.parse_args()
    try:
        run(a.city, a.days, a.decision_hour, a.stake, a.min_edge, a.fee_coef, a.window, a.min_hist, a.max_trades, a.day_offset, a.lead)
    except Exception as e:
        log(f"FAILED: {type(e).__name__}: {e}")
        outdir = os.path.join(os.path.dirname(__file__), "results", a.city)
        os.makedirs(outdir, exist_ok=True)
        with open(os.path.join(outdir, "summary.md"), "w") as fh:
            fh.write("# Backtest failed\n\n```\n" + "\n".join(LOG) + "\n```\n")
        sys.exit(0)
