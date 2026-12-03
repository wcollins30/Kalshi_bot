"""Limit-order (maker) test on saved 1-minute BTC quotes. Paper only.
At T minutes left, join the best BID on the favorite side (side mid 70-95c) instead of paying the ask.
Filled only if, later before close, that side's ASK drops strictly BELOW our bid (someone sold through our price;
conservative). Maker fee 0.0175 x P x (1-P) (Kalshi charges makers on some markets, 0 on others).
Compares with paying the ask at the same moment."""
import collections, csv, gzip, math, os, random, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "backtest"))
import weather_backtest as wb

def run(series, checks):
    per = collections.defaultdict(dict)
    with gzip.open(os.path.join(H, "results", "late_favorite", series, "quotes.csv.gz"), "rt") as fh:
        for r in csv.DictReader(fh):
            b = float(r["yes_bid"]) if r["yes_bid"] not in ("", "None") else None
            a = float(r["yes_ask"]) if r["yes_ask"] not in ("", "None") else None
            per[r["ticker"]][int(r["mins_left"])] = (b, a, r["result"], r["close"])
    print(f"\n=== {series}: {len(per)} markets")
    for T in checks:
        maker, taker = [], []
        for tk, mm in per.items():
            if T not in mm: continue
            b, a, res, close = mm[T]
            if b is None or a is None or a - b > 0.10: continue
            for side, bid, ask, later_ask in (
                ("YES", b, a, lambda q: q[1]),
                ("NO", round(1 - a, 4), round(1 - b, 4), lambda q: None if q[0] is None else round(1 - q[0], 4))):
                mid = (bid + ask) / 2
                if not 0.70 <= mid <= 0.95: continue
                won = (res == "yes") == (side == "YES")
                n = max(int(10 // ask), 1)
                fee_t = wb.taker_fee(n, ask, 0.07)
                taker.append((n * ((1 - ask) if won else -ask) - fee_t, n * ask + fee_t, close))
                filled = any(m < T and mm[m][1] is not None and later_ask(mm[m]) is not None and later_ask(mm[m]) < bid
                             for m in mm)
                if filled and bid > 0:
                    n2 = max(int(10 // bid), 1)
                    fee_m = math.ceil(0.0175 * n2 * bid * (1 - bid) * 100 - 1e-9) / 100
                    maker.append((n2 * ((1 - bid) if won else -bid) - fee_m, n2 * bid + fee_m, close, won))
        def s(x):
            if not x: return "none"
            p = sum(t[0] for t in x); c = sum(t[1] for t in x)
            return f"{len(x)} bets, P&L ${p:,.0f} ({p / c * 100:+.1f}%)"
        mk = s(maker); wr = (sum(t[3] for t in maker) / len(maker)) if maker else 0
        print(f"{T:>3} min left | pay the ask: {s(taker)} | post a bid: {mk}, filled {len(maker)}/{len(taker)}, win {wr:.1%}")

run("KXBTC15M", [10, 8, 5, 3])
run("KXBTCD", [30, 20, 15, 10, 5])
