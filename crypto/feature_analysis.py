"""What separates ~80c favorites that win from ones that lose?

Uses the minute quotes saved by late_favorite_backtest.py plus Coinbase 1-minute BTC prices.
One bet per market: the first minute (within the last WINDOW minutes) that a side's ask is 77-85c.
Features are only things known at that minute.

Honest test: cutoffs and the model are fit on the OLDEST 2/3 of markets (train) and scored on
the NEWEST 1/3 (test). Only results that hold up in test count.
Output: crypto/results/late_favorite/<SERIES>/features.md
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import gzip
import math
import os
import random
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backtest"))
import weather_backtest as wb  # noqa: E402

WINDOW = {"KXBTC15M": 10, "KXBTCD": 30}
LO, HI = 0.77, 0.85  # overridden by --lo/--hi


def coinbase_minutes(start: dt.datetime, end: dt.datetime) -> dict[int, float]:
    out: dict[int, float] = {}
    cur = start
    while cur < end:
        nxt = min(cur + dt.timedelta(minutes=300), end)
        res = wb.get_json("https://api.exchange.coinbase.com/products/BTC-USD/candles",
                          {"granularity": 60, "start": cur.isoformat(), "end": nxt.isoformat()})
        if isinstance(res, list):
            for row in res:
                out[int(row[0])] = float(row[4])  # close of the minute starting at row[0]
        cur = nxt
        time.sleep(0.12)
    return out


def price_known_at(px: dict[int, float], ts: int) -> float | None:
    # close of the minute that ended at ts (started at ts-60); fall back a few minutes
    for back in range(1, 4):
        v = px.get(ts - 60 * back)
        if v is not None:
            return v
    return None


def load_quotes(path: str) -> dict[str, list[dict]]:
    per: dict[str, list[dict]] = {}
    with gzip.open(path, "rt") as fh:
        for r in csv.DictReader(fh):
            r["mins_left"] = int(r["mins_left"])
            for k in ("yes_bid", "yes_ask"):
                r[k] = float(r[k]) if r[k] not in ("", "None") else None
            per.setdefault(r["ticker"], []).append(r)
    return per


def side_prices(r: dict) -> dict[str, tuple[float | None, float | None]]:
    """side -> (ask, bid) for that side."""
    yb, ya = r["yes_bid"], r["yes_ask"]
    return {"YES": (ya, yb), "NO": (None if yb is None else round(1 - yb, 4), None if ya is None else round(1 - ya, 4))}


def logistic_fit(X, y, l2=1.0, iters=400, lr=0.1):
    n, k = len(X), len(X[0])
    w = [0.0] * k
    for _ in range(iters):
        g = [0.0] * k
        for xi, yi in zip(X, y):
            z = sum(a * b for a, b in zip(w, xi))
            p = 1 / (1 + math.exp(-max(min(z, 30), -30)))
            for j in range(k):
                g[j] += (p - yi) * xi[j]
        for j in range(k):
            w[j] -= lr * (g[j] / n + (l2 * w[j] / n if j else 0))
    return w


def predict(w, x):
    z = sum(a * b for a, b in zip(w, x))
    return 1 / (1 + math.exp(-max(min(z, 30), -30)))


def run(series: str, stake: float, coef: float, tag: str = "") -> None:
    base = os.path.join(os.path.dirname(__file__), "results", "late_favorite", series)
    per = load_quotes(os.path.join(base, "quotes.csv.gz"))
    wb.log(f"=== Feature analysis {series}: {len(per)} markets with quotes ===")
    closes = {tk: dt.datetime.fromisoformat(rs[0]["close"]) for tk, rs in per.items()}
    # strikes from the market listing
    first = min(closes.values()) - dt.timedelta(days=1)
    ms = wb.list_settled_markets(series, {"min_close_ts": int(first.timestamp())})
    strike = {}
    for m in ms:
        k = m.get("floor_strike") if m.get("floor_strike") is not None else m.get("cap_strike")
        if m.get("ticker") in per and k is not None:
            strike[m["ticker"]] = (float(k), m.get("strike_type"))
    wb.log(f"  strikes found for {len(strike)} markets")
    px = coinbase_minutes(first, max(closes.values()) + dt.timedelta(minutes=5))
    wb.log(f"  coinbase 1-minute prices: {len(px)}")

    bets = []
    win = WINDOW[series]
    for tk, rs in per.items():
        by_min = {r["mins_left"]: r for r in rs}
        close_ts = int(closes[tk].timestamp())
        for mins in range(win, 0, -1):
            r = by_min.get(mins)
            if not r:
                continue
            hit = None
            for side, (ask, bid) in side_prices(r).items():
                if ask is not None and LO <= ask <= HI:
                    hit = (side, ask, bid)
            if not hit:
                continue
            side, ask, bid = hit
            ts = close_ts - mins * 60
            f = dict(ticker=tk, close=closes[tk].isoformat(), side=side, price=ask, mins_left=mins,
                     won=(r["result"] == "yes") == (side == "YES"))
            f["spread"] = None if bid is None else round(ask - bid, 4)
            prev = by_min.get(mins + 3)
            f["mom3"] = None
            if prev:
                pa = side_prices(prev)[side][0]
                f["mom3"] = None if pa is None else round(ask - pa, 4)  # + = side got pricier (climbed to 80)
            hr = closes[tk].astimezone(wb_et()).hour
            f["us_hours"] = 1 if 9 <= hr < 17 else 0
            f["hour_et"] = hr
            f["is_yes"] = 1 if side == "YES" else 0
            # BTC features
            spot = price_known_at(px, ts)
            rets = []
            for k_ in range(30):
                a, b = px.get(ts - 60 * (k_ + 1)), px.get(ts - 60 * (k_ + 2))
                if a and b:
                    rets.append(math.log(a / b))
            vol1m = (sum(x * x for x in rets) / len(rets)) ** 0.5 if len(rets) >= 20 else None
            f["vol30"] = None if vol1m is None else round(vol1m * 1e4, 3)  # bp per minute
            p5 = px.get(ts - 360)
            f["btc_ret5"] = None if not (spot and p5) else round(math.log(spot / p5) * 1e4, 2)
            f["z"] = None
            f["p_model"] = None
            if spot and vol1m and tk in strike:
                k, st = strike[tk]
                z = math.log(spot / k) / (vol1m * math.sqrt(mins))
                p_yes = wb.norm_cdf(z)
                f["z"] = round(z if side == "YES" else -z, 3)  # + = BTC on the bet's side of the line
                f["p_model"] = round(p_yes if side == "YES" else 1 - p_yes, 4)
                if f["btc_ret5"] is not None and side == "NO":
                    f["btc_ret5"] = -f["btc_ret5"]  # + = BTC moving toward the bet's side
            f["edge_model"] = None if f["p_model"] is None else round(f["p_model"] - ask, 4)
            bets.append(f)
            break
    bets.sort(key=lambda b: b["close"])
    cut = int(len(bets) * 2 / 3)
    train, test = bets[:cut], bets[cut:]
    wb.log(f"  bets (first touch {LO * 100:.0f}-{HI * 100:.0f}c in last {win} min): {len(bets)}; "
           f"train {len(train)} to {train[-1]['close'][:10] if train else '-'}, test {len(test)}")

    def fee_c(p):
        c = max(int(stake // p), 1)
        return wb.taker_fee(c, p, coef) / c

    def pnl(b):
        c = max(int(stake // b["price"]), 1)
        fee = wb.taker_fee(c, b["price"], coef)
        return c * ((1 - b["price"]) if b["won"] else -b["price"]) - fee, c * b["price"] + fee

    def stats(bs):
        if not bs:
            return "0 bets"
        p = [pnl(b) for b in bs]
        roi = sum(a for a, _ in p) / sum(c for _, c in p) * 100
        wr = sum(b["won"] for b in bs) / len(bs)
        se = math.sqrt(wr * (1 - wr) / len(bs))
        be = sum(b["price"] + fee_c(b["price"]) for b in bs) / len(bs)
        return f"{len(bs)} bets, win {wr:.1%} (±{1.96 * se:.1%}), break-even ~{be:.1%}, ${sum(a for a, _ in p):,.0f} ({roi:+.1f}%)"

    rep = [f"# What separates winning {LO * 100:.0f}-{HI * 100:.0f}c bets? ({series})", "",
           f"One bet per market: first minute in the last {win} minutes a side's ask is {LO * 100:.0f}-{HI * 100:.0f}c. "
           f"${stake:.0f} per bet, taker fee. Train = oldest 2/3, test = newest 1/3 (never used to pick anything).", "",
           f"- All bets, train: {stats(train)}", f"- All bets, test: {stats(test)}", "",
           "## One feature at a time (cutoffs set on train)",
           "A feature is only interesting if the same bucket is good in BOTH train and test.", ""]
    feats = ["mins_left", "spread", "mom3", "vol30", "btc_ret5", "z", "edge_model", "us_hours", "is_yes"]
    for fn in feats:
        tv = sorted(b[fn] for b in train if b[fn] is not None)
        if len(tv) < 30:
            rep.append(f"### {fn}: not enough data")
            continue
        if len(set(tv)) <= 2:
            cuts = sorted(set(tv))
            buckets = [(f"= {c}", lambda v, c=c: v == c) for c in cuts]
        else:
            c1, c2 = tv[len(tv) // 3], tv[2 * len(tv) // 3]
            buckets = [(f"<= {c1}", lambda v, c1=c1: v <= c1), (f"{c1} to {c2}", lambda v, c1=c1, c2=c2: c1 < v <= c2),
                       (f"> {c2}", lambda v, c2=c2: v > c2)]
        rep.append(f"### {fn}")
        for nm, fnc in buckets:
            rep.append(f"- {nm}: train {stats([b for b in train if b[fn] is not None and fnc(b[fn])])} | "
                       f"test {stats([b for b in test if b[fn] is not None and fnc(b[fn])])}")
        rep.append("")

    # combined model: logistic on standardized features, fit on train
    use = [fn for fn in ["mins_left", "spread", "mom3", "vol30", "btc_ret5", "z", "us_hours", "is_yes", "price"]
           if sum(b.get(fn) is not None for b in train) > 0.8 * len(train)]
    tr = [b for b in train if all(b.get(fn) is not None for fn in use)]
    te = [b for b in test if all(b.get(fn) is not None for fn in use)]
    if len(tr) > 200 and te:
        mu = {fn: sum(b[fn] for b in tr) / len(tr) for fn in use}
        sd = {fn: (sum((b[fn] - mu[fn]) ** 2 for b in tr) / len(tr)) ** 0.5 or 1 for fn in use}
        vec = lambda b: [1.0] + [(b[fn] - mu[fn]) / sd[fn] for fn in use]
        w = logistic_fit([vec(b) for b in tr], [1.0 if b["won"] else 0.0 for b in tr])
        rep += ["## Combined model (logistic regression, fit on train only)",
                "Weights (+ = more likely to win): " + ", ".join(f"{fn} {wt:+.2f}" for fn, wt in zip(use, w[1:])), ""]
        for margin in ((0.0, 0.005, 0.01, 0.02) if LO >= 0.9 else (0.0, 0.02, 0.04, 0.06)):
            pick_tr = [b for b in tr if predict(w, vec(b)) > b["price"] + fee_c(b["price"]) + margin]
            pick_te = [b for b in te if predict(w, vec(b)) > b["price"] + fee_c(b["price"]) + margin]
            rep.append(f"- Bet only when model says win chance > price + fee + {margin:.2f}: "
                       f"train {stats(pick_tr)} | **test {stats(pick_te)}**")
        rep.append("")
    losers = [b for b in bets if not b["won"]]
    if losers and len(losers) <= 120:
        rep += ["## Every losing bet (look for what they share)", "",
                "| close | side | price | min left | spread | mom3 | z | vol30 | btc_ret5 |", "|---|---|---|---|---|---|---|---|---|"]
        for b in losers:
            rep.append(f"| {b['close'][:16]} | {b['side']} | {b['price']} | {b['mins_left']} | {b['spread']} | {b['mom3']} | "
                       f"{b['z']} | {b['vol30']} | {b['btc_ret5']} |")
        rep.append("")
    with open(os.path.join(base, f"bets_features{tag}.csv"), "w", newline="") as fh:
        if bets:
            wr_ = csv.DictWriter(fh, fieldnames=list(bets[0]))
            wr_.writeheader()
            wr_.writerows(bets)
    rep += ["", "## Data log", "```"] + wb.LOG + ["```"]
    with open(os.path.join(base, f"features{tag}.md"), "w") as fh:
        fh.write("\n".join(rep) + "\n")
    print("\n".join(rep))


def wb_et():
    from zoneinfo import ZoneInfo
    return ZoneInfo("America/New_York")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--series", default="KXBTC15M")
    ap.add_argument("--stake", type=float, default=10.0)
    ap.add_argument("--fee-coef", type=float, default=0.07)
    ap.add_argument("--lo", type=float, default=0.77)
    ap.add_argument("--hi", type=float, default=0.85)
    a = ap.parse_args()
    LO, HI = a.lo, a.hi
    tag = "" if (a.lo, a.hi) == (0.77, 0.85) else f"_{round(a.lo * 100)}_{round(a.hi * 100)}"
    try:
        run(a.series, a.stake, a.fee_coef, tag)
    except Exception as e:
        import traceback
        wb.log(f"FAILED: {type(e).__name__}: {e}\n{traceback.format_exc()[-1500:]}")
        base = os.path.join(os.path.dirname(__file__), "results", "late_favorite", a.series)
        os.makedirs(base, exist_ok=True)
        with open(os.path.join(base, f"features{tag}.md"), "w") as fh:
            fh.write("# Feature analysis failed\n\n```\n" + "\n".join(wb.LOG) + "\n```\n")
