"""Backtest daily AAA gas markets with a trend model. Paper only. Runs on data from gas/collect.py.

Model (walk-forward: every number is fit only on days BEFORE the day being traded):
  tomorrow's change = b1*today's change + b2*yesterday's + b3*the day before (pooled regression, all series)
  spread of errors  = recent root-mean-square error for that series (pooled until it has 15 days)
  P(AAA > strike)   = normal distribution around today's value + predicted change
Decision times: 12:00, 17:00 and 21:00 ET the day before (yesterday's AAA value is already published).
Buy at the ask if model chance - price - fee >= min edge. One trade (best edge) per event per decision time.
Writes gas/results/summary.md and gas/results/trades.csv
"""
import argparse
import csv
import datetime as dt
import glob
import gzip
import math
import os
import random
import sys
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backtest"))
import weather_backtest as wb  # noqa: E402

ET = ZoneInfo("America/New_York")
HERE = os.path.dirname(__file__)


def load():
    vals = {}
    for f in glob.glob(os.path.join(HERE, "results", "raw", "values_*.csv")):
        for r in csv.DictReader(open(f)):
            vals.setdefault(r["series"], {})[dt.date.fromisoformat(r["date"])] = float(r["value"])
    quotes = {}
    for f in glob.glob(os.path.join(HERE, "results", "raw", "quotes_*.csv.gz")):
        with gzip.open(f, "rt") as fh:
            for r in csv.DictReader(fh):
                if not r["end_ts"]:
                    continue
                key = (r["series"], r["date"], r["ticker"])
                quotes.setdefault(key, dict(strike=float(r["strike"]), result=r["result"], rows=[]))["rows"].append(
                    (int(r["end_ts"]), float(r["bid"]) if r["bid"] else None, float(r["ask"]) if r["ask"] else None,
                     float(r["volume"] or 0)))
    for q in quotes.values():
        q["rows"].sort()
    return vals, quotes


def solve3(A, y):
    # least squares for 3 coefficients via normal equations (with tiny ridge)
    n = len(A[0])
    M = [[sum(a[i] * a[j] for a in A) + (1e-9 if i == j else 0) for j in range(n)] for i in range(n)]
    v = [sum(a[i] * t for a, t in zip(A, y)) for i in range(n)]
    for i in range(n):  # gaussian elimination
        p = max(range(i, n), key=lambda r: abs(M[r][i]))
        M[i], M[p], v[i], v[p] = M[p], M[i], v[p], v[i]
        for r in range(n):
            if r != i and M[i][i]:
                f = M[r][i] / M[i][i]
                M[r] = [a - f * b for a, b in zip(M[r], M[i])]
                v[r] -= f * v[i]
    return [v[i] / M[i][i] if M[i][i] else 0 for i in range(n)]


def main(min_edge, stake, coef, hours):
    vals, quotes = load()
    log = [f"series {len(vals)}, days of values {sum(len(v) for v in vals.values())}, markets with quotes {len(quotes)}"]
    # changes on consecutive days
    ch = {s: {d: v[d] - v[d - dt.timedelta(days=1)] for d in v if d - dt.timedelta(days=1) in v} for s, v in vals.items()}
    all_dates = sorted({d for v in vals.values() for d in v})

    # walk-forward predictions for every (series, date D): uses changes up to D-1 only
    preds = {}
    hist_X, hist_y = [], []          # training rows (pooled), appended as days pass
    resid = {s: [] for s in vals}    # per-series residuals of past predictions
    coefs = [0.0, 0.0, 0.0]
    naive_resid = []
    for D in all_dates:
        if len(hist_y) >= 60:
            coefs = solve3(hist_X, hist_y)
        todays_rows = []
        for s, v in vals.items():
            d1, d2, d3 = (D - dt.timedelta(days=k) for k in (1, 2, 3))
            if d1 not in v:
                continue
            lags = [ch[s].get(d1), ch[s].get(d2), ch[s].get(d3)]
            if None in lags:
                continue
            mu_ch = sum(c * l for c, l in zip(coefs, lags))
            pooled = [x for r in resid.values() for x in r[-30:]]
            rs = resid[s][-30:] if len(resid[s]) >= 15 else pooled
            sd = math.sqrt(sum(x * x for x in rs) / len(rs)) if len(rs) >= 15 else None
            if sd is not None:
                preds[(s, D)] = dict(level=v[d1], mu=v[d1] + mu_ch, sd=max(sd, 0.003), lags=lags)
            if D in ch[s]:
                todays_rows.append((s, lags, ch[s][D], mu_ch))
        for s, lags, y, mu_ch in todays_rows:  # learn from day D only after predicting it
            hist_X.append(lags)
            hist_y.append(y)
            resid[s].append(y - mu_ch)
            naive_resid.append(y)
    log.append(f"final trend coefficients (today, yesterday, day before): {[round(c, 3) for c in coefs]}")
    r_model = [x for r in resid.values() for x in r]
    log.append(f"typical daily move (no-change error) {math.sqrt(sum(x * x for x in naive_resid) / len(naive_resid)) * 100:.2f}c; "
               f"trend-model error {math.sqrt(sum(x * x for x in r_model) / len(r_model)) * 100:.2f}c")

    def p_above(pr, k):
        return 1 - wb.norm_cdf((k - pr["mu"]) / pr["sd"])

    rows = []
    for (s, date, tk), q in quotes.items():
        D = dt.date.fromisoformat(date)
        pr = preds.get((s, D))
        if not pr:
            continue
        for h in hours:
            ts = int(dt.datetime(D.year, D.month, D.day, h, tzinfo=ET).timestamp()) - 86400
            cand = [r for r in q["rows"] if r[0] <= ts and ts - r[0] <= 2 * 3600]
            if not cand:
                continue
            _, bid, ask, _ = cand[-1]
            if bid is None or ask is None or ask - bid > 0.25:
                continue
            p = p_above(pr, q["strike"])
            rows.append(dict(series=s, date=date, ticker=tk, hour=h, strike=q["strike"], bid=bid, ask=ask,
                             p_model=round(p, 4), level=pr["level"], mu=round(pr["mu"], 4), sd=round(pr["sd"], 4),
                             won_yes=q["result"] == "yes"))
    log.append(f"priced quotes (decision hours {hours} ET day before, spread <= 25c): {len(rows)}")
    ys = [1.0 if r["won_yes"] else 0.0 for r in rows]
    mid = [(r["bid"] + r["ask"]) / 2 for r in rows]
    bri = lambda ps: sum((p - y) ** 2 for p, y in zip(ps, ys)) / len(ys)
    out = ["# Gas (AAA daily) trend-model backtest", "",
           f"Run {dt.datetime.now(dt.timezone.utc).replace(tzinfo=None).isoformat(timespec='minutes')}Z. Paper only. Walk-forward (no peeking). "
           f"Buy at ask, ${stake:.0f}/trade, fee {coef}, min edge {min_edge:.2f}.", "",
           "## Accuracy (Brier, lower is better)",
           f"- Market mid: {bri(mid):.4f}  |  Trend model: {bri([r['p_model'] for r in rows]):.4f}  ({len(rows)} quotes)", ""]

    best = {}
    for r in rows:
        for side, price, pw, won in (("YES", r["ask"], r["p_model"], r["won_yes"]),
                                     ("NO", round(1 - r["bid"], 4), 1 - r["p_model"], not r["won_yes"])):
            if not 0.03 <= price <= 0.97:
                continue
            c = max(int(stake // price), 1)
            fee = wb.taker_fee(c, price, coef)
            edge = pw - price - fee / c
            key = (r["series"], r["date"], r["hour"])
            if edge >= min_edge and (key not in best or edge > best[key]["edge"]):
                best[key] = dict(series=r["series"], date=r["date"], hour=r["hour"], ticker=r["ticker"], side=side,
                                 price=price, contracts=c, fee=fee, p_model=round(pw, 4), edge=round(edge, 4), won=won,
                                 cost=round(c * price + fee, 2), pnl=round(c * ((1 - price) if won else -price) - fee, 2))
    trades = sorted(best.values(), key=lambda t: t["date"])

    def summ(ts, label):
        if not ts:
            return [f"- {label}: no trades"]
        risk = sum(t["cost"] for t in ts)
        pnl = sum(t["pnl"] for t in ts)
        w = sum(t["won"] for t in ts)
        lines = [f"- {label}: {len(ts)} trades, won {w} ({w / len(ts):.0%}), avg price {sum(t['price'] for t in ts) / len(ts) * 100:.0f}c, "
                 f"avg model edge {sum(t['edge'] for t in ts) / len(ts) * 100:.1f}c; risked ${risk:,.0f}, P&L ${pnl:,.2f} ({pnl / risk * 100:+.1f}%)"]
        random.seed(5)
        pl = [t["pnl"] for t in ts]
        bs = sorted(sum(random.choice(pl) for _ in pl) for _ in range(2000))
        lines.append(f"  - Luck check: 5th pct ${bs[100]:,.0f}, median ${bs[1000]:,.0f}, 95th ${bs[1900]:,.0f}; chance of a loss {sum(b < 0 for b in bs) / 20:.0f}%")
        return lines

    out.append("## Paper trades")
    out += summ(trades, "All")
    h = len(trades) // 2
    out += summ(trades[:h], f"First half ({trades[0]['date'] if trades else ''} on)")
    out += summ(trades[h:], f"Second half ({trades[h]['date'] if trades else ''} on)")
    out += summ([t for t in trades if t["series"] == "KXAAAGASD"], "National only")
    out += summ([t for t in trades if t["series"] != "KXAAAGASD"], "States only")
    for hr in hours:
        out += summ([t for t in trades if t["hour"] == hr], f"{hr}:00 ET")
    out.append("")
    per = {}
    for t in trades:
        per.setdefault(t["series"], []).append(t)
    out += ["## By series (P&L)", ", ".join(f"{s[9:] or 'US'} ${sum(t['pnl'] for t in v):,.0f} ({len(v)})"
                                            for s, v in sorted(per.items(), key=lambda kv: -sum(t['pnl'] for t in kv[1]))), ""]
    out += ["## Log"] + [f"- {x}" for x in log]
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    with open(os.path.join(HERE, "results", "summary.md"), "w") as fh:
        fh.write("\n".join(out) + "\n")
    with open(os.path.join(HERE, "results", "trades.csv"), "w", newline="") as fh:
        if trades:
            w = csv.DictWriter(fh, fieldnames=list(trades[0]))
            w.writeheader()
            w.writerows(trades)
    print("\n".join(out))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-edge", type=float, default=0.05)
    ap.add_argument("--stake", type=float, default=10.0)
    ap.add_argument("--fee-coef", type=float, default=0.07)
    ap.add_argument("--hours", default="12,17,21")
    a = ap.parse_args()
    main(a.min_edge, a.stake, a.fee_coef, [int(x) for x in a.hours.split(",")])
