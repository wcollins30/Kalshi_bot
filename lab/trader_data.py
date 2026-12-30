"""Collects what the money learner (lab/trader.py) studies. Past data only, no keys, no bets.
Usage: python lab/trader_data.py SHARD SHARDS  -> trader_SHARD.csv.gz   |   python lab/trader_data.py check"""
import csv, datetime as dt, gzip, math, os, random, re, sys, time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "..", "backtest"), os.path.join(H, "..", "scanner")]
import weather_backtest as wb

utc = dt.timezone.utc; FIRST, LAST = dt.date(2026, 8, 1), dt.date(2026, 12, 28); PER_SERIES, PER_GROUP = 240, 14
MOMENTS = (1440, 360, 180, 120, 60, 20)                    # minutes before the market's SCHEDULED end (never its actual end, which would be peeking)
QUICK = (5, 9, 12)                                         # minutes after opening, for the 15-minute markets
stamp = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
NUMS = ["mid", "gap", "left", "age", "vol_all", "vol60", "vol10", "oi", "m1", "m5", "m15", "m60", "m360", "swing60", "hi60", "lo60", "gapavg", "trades", "buyshare", "buyshare10", "bigbuy", "bigsell", "lastside", "since",
        "press", "hour", "weekday"]
FIELDS = ["series", "group", "event", "ticker", "t", "day", "quick", "yes", "bid", "ask", "bid_next", "ask_next"] + NUMS


def api(path, params):
    for k in range(3):
        r = wb.kalshi(path, params)
        if r and "__error__" not in r: return r
        if r and r.get("__error__") in (400, 404): return None
        time.sleep(2 + 3 * k)
    return None


def series():
    """The busiest repeating series of every kind: up to PER_GROUP from each category and rhythm. [(series, group)]"""
    s = {}
    for r in csv.DictReader(open(os.path.join(H, "..", "scanner", "out", "series_all.csv"), newline="")): s.setdefault(r["series"], r)
    g = defaultdict(list)
    for r in s.values():
        if int(r["events"] or 0) >= 8 and float(r["volume"] or 0) >= 50000: g[(r["category"], "15m" if r["frequency"] == "fifteen_min" else "other")].append(r)
    return sorted((r["series"], f"{k[0]} {k[1]}") for k, v in g.items() for r in sorted(v, key=lambda r: -float(r["volume"]))[:PER_GROUP * (3 if k[0] == "Sports" else 1)])


def markets(name):
    """A random sample of this series' settled markets, spread evenly over the months."""
    a, z = (int(dt.datetime.combine(d, dt.time(0), utc).timestamp()) for d in (FIRST, LAST + dt.timedelta(days=1))); out = {}
    for path, extra in (("/markets", {"status": "settled"}), ("/historical/markets", {})):
        for lo in range(a, z, 15 * 86400):
            cur = None
            for _ in range(3):
                r = api(path, {"series_ticker": name, "min_close_ts": lo, "max_close_ts": min(lo + 15 * 86400, z), "limit": 1000, **extra, **({"cursor": cur} if cur else {})})
                if not r: break
                for m in r.get("markets") or []:
                    if m.get("result") in ("yes", "no") and m.get("close_time") and a <= stamp(m["close_time"]) < z and float(m.get("volume_fp") or m.get("volume") or 0) >= 200: out[m["ticker"]] = m
                cur = r.get("cursor")
                if not cur: break
    by = defaultdict(list); r = random.Random(name)          # chosen without looking at results
    for m in sorted(out.values(), key=lambda m: m["ticker"]): by[m["close_time"][:7]].append(m)
    return [m for ms in by.values() for m in r.sample(ms, min(len(ms), PER_SERIES // 5))]


def dollars(x, *keys):
    for k in keys:
        if x.get(k) is not None: v = float(x[k]); return v / 100 if isinstance(x[k], int) else v
    return None


def candles(m, a, z, period):
    s = m["ticker"].split("-")[0]
    for path in (f"/series/{s}/markets/{m['ticker']}/candlesticks", f"/historical/markets/{m['ticker']}/candlesticks"):
        r = api(path, {"start_ts": int(a), "end_ts": int(z), "period_interval": period}); out = []
        for c in (r or {}).get("candlesticks") or []:
            b, k = (dollars(c.get(q) or {}, "close_dollars", "close") for q in ("yes_bid", "yes_ask"))
            if b is not None and k is not None: out.append((c["end_period_ts"], b, k, float(c.get("volume_fp") or c.get("volume") or 0), float(c.get("open_interest_fp") or c.get("open_interest") or 0)))
        if out: return sorted(out)
    return []


def tape(ticker, t):
    """The last 200 trades up to this moment, newest first."""
    for path in ("/markets/trades", "/historical/trades"):
        r = api(path, {"ticker": ticker, "max_ts": int(t), "limit": 200}); x = (r or {}).get("trades") or []
        if x: return [(stamp(q["created_time"]), float(q["yes_price_dollars"]), float(q["count_fp"]), (q.get("taker_outcome_side") or q.get("taker_side")) == "yes") for q in x]
    return []


def features(m, t, quick, C, T, end):
    """One row: only things known at time t. bid_next / ask_next: what was really on offer a minute later, when we would trade."""
    past = [c for c in C if c[0] <= t]; nxt = [c for c in C if t < c[0] <= t + 180]
    if not past or not nxt or t - past[-1][0] > 7200: return None
    _, b, a, _, oi = past[-1]; mid = (a + b) / 2; T = [x for x in T if x[0] <= t]
    if not (0 < b < a < 1) or a - b > 0.10 + 1e-9 or not 0.03 <= mid <= 0.97: return None
    def ago(s): x = [c for c in past if c[0] <= t - s]; return mid - (x[-1][1] + x[-1][2]) / 2 if x else math.nan
    w = [c for c in past if c[0] > t - 3600]; mids = [(c[1] + c[2]) / 2 for c in w] or [mid]; vol = sum(c[3] for c in past); v60 = sum(c[3] for c in w); v10 = sum(c[3] for c in w if c[0] > t - 600)
    if vol < 200: return None
    q = sum(x[2] for x in T) or 1; r10 = [x for x in T if x[0] > t - 600]; q10 = sum(x[2] for x in r10); L = lambda v: math.log1p(v); d = dt.datetime.fromtimestamp(t, utc)
    vals = [mid, a - b, L(max(end - t, 0) / 60), L((t - stamp(m["open_time"])) / 60), L(vol), L(v60), L(v10), L(oi), ago(60), ago(300), ago(900), ago(3600), ago(21600), (sum((y - x) ** 2 for x, y in zip(mids, mids[1:]))) ** .5, max(mids) - mid, min(mids) - mid,
            sum(c[2] - c[1] for c in w) / len(w) if w else a - b, len(T), sum(x[2] for x in T if x[3]) / q if T else math.nan, sum(x[2] for x in r10 if x[3]) / q10 if q10 else math.nan, L(max((x[2] for x in T if x[3]), default=0)), L(max((x[2] for x in T if not x[3]), default=0)),
            (1 if T[0][3] else -1) if T else 0, L(t - T[0][0]) if T else math.nan, sum(x[2] * (1 if x[3] else -1) * 0.5 ** ((t - x[0]) / 300) for x in T) / (sum(x[2] * 0.5 ** ((t - x[0]) / 300) for x in T) or 1), d.hour + d.minute / 60, d.weekday()]
    return [t, d.date().isoformat(), int(quick), int(m["result"] == "yes"), b, a, nxt[0][1], nxt[0][2]] + [round(v, 5) for v in vals]


def rows(job):
    """Every decision moment for one market."""
    m, name, group = job; o, c = stamp(m["open_time"]), stamp(m["close_time"]); quick = "15m" in group; end = o + 900 if quick else stamp(m.get("expected_expiration_time") or m["close_time"])
    times = [o + 60 * k for k in QUICK] if quick else [end - 60 * k for k in MOMENTS]; times = [int(t) // 60 * 60 for t in times if o + 120 < t < c - 60 and (t - o > 3600 or quick)]
    if not times: return []
    C = candles(m, times[0] - 22000, times[-1] + 240, 1)
    out = []
    for t in times:
        if not any(t - 7200 < x[0] <= t for x in C): continue
        f = features(m, t, quick, C, tape(m["ticker"], t), end)
        if f: out.append([name, group, m["event_ticker"], m["ticker"]] + f)
    return out


def collect(shard, shards):
    S = series(); mine = S[shard::shards]; print(len(S), "series;", len(mine), "in this shard", flush=True); start = time.time(); n = k = 0
    with gzip.open(f"trader_{shard}.csv.gz", "wt", newline="") as fh, ThreadPoolExecutor(6) as ex:
        w = csv.writer(fh); w.writerow(FIELDS)
        for name, group in mine:
            if time.time() - start > 4.5 * 3600: print("out of time, stopping early", flush=True); break
            ms = markets(name); got = [r for rs in ex.map(rows, [(m, name, group) for m in ms]) for r in rs]; w.writerows(got); n += len(got); k += len(ms); print(f"{name}: {len(ms)} markets, {len(got)} moments ({(time.time() - start) / 60:.0f} min)", flush=True)
    print(f"done: {k} markets, {n} moments"); assert n > 0


def check():
    S = series(); print(len(S), "series:", sorted({g for _, g in S})); bad = 0
    for name in ("KXBTC15M", "KXNCAAMBGAME", "KXHIGHNY", "KXTRUMPMENTION"):
        g = dict(S).get(name, "x other"); ms = markets(name); r = [x for m in ms[:12] for x in rows((m, name, g))]; same = sum(abs(stamp(m.get("expected_expiration_time") or m["close_time"]) - stamp(m["close_time"])) < 60 for m in ms)
        print(name, len(ms), "markets,", len(r), "moments from 12;", same, "have a scheduled end equal to the real one; months", sorted({m["close_time"][:7] for m in ms}), flush=True); print("  ", dict(zip(FIELDS, r[-1])) if r else None); bad += not r
    if bad > 1: raise SystemExit("CHECK FAILED")
    print("CHECK OK")


if __name__ == "__main__": check() if sys.argv[1] == "check" else collect(int(sys.argv[1]), int(sys.argv[2]))
