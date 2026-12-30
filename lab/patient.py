"""Is it better to WAIT? The "no rain" bets, posting an offer instead of paying the asking price. Past data only. No bets, no effect on any bot.

Idea (Will, Dec 30, 2026), from how the wallet HomeRunHazard trades: decide what a bet is worth, post an offer, let others come to you.
Everything below was fixed before any trade history was pulled:
  Markets   KXRAIN, Jul 15 - Dec 28, 2026, where 24 hours before close "no rain" could be bought at 70-98c with a 1c gap (the norain bot's rule).
  Taking    buy at the asking price, taker fee, $10. What the bot does now.
  Waiting   post an offer to buy "no rain" 1c lower, at the best bid, from 24 to 12 hours before close. No fee (Kalshi charges none on waiting
            offers in series it does not list; the check below reads KXRAIN's own setting and adds the fee if it has one). Unfilled = no bet.
  Filled?   others are ahead of us in line and we can't see how many, so three answers:
              strict   somebody traded at a WORSE price than ours, so everyone at our price must have been filled. The verdict uses this one.
              middle   150 contracts plus our own traded at our price or worse.
              easy     anything at all traded at our price.
  The catch we are testing: offers fill most when the news turns against us. If so, the losers fill and the winners don't.
  PASS      with strict fills: 100+ filled bets, a profit with t >= 2 by day, AND more profit in total than taking made on the same markets.
            A pass earns a paper version beside the norain bot. No second version with other prices or hours.
  Known limit  the 1c-gap rule itself was found partly on these days, so both sides look better than they will. The comparison is the point.
Usage: python lab/patient.py check | score"""
import datetime as dt, math, os, sys, time
from collections import defaultdict
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, ".."); sys.path[:0] = [H, os.path.join(ROOT, "backtest"), os.path.join(ROOT, "scanner")]
import rain_learner as R
OUT = os.path.join(H, "out", "patient.md"); LINE = 150; MONTHS = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()


def signals():
    """[(ticker, day, result, no ask, our offer, close time)] for every market the bot's rule would have bought."""
    rows, hours = R.quotes(); hours.setdefault("ORL", 5); out, seen = [], set()
    for day, city, res, bid, ask in rows:
        p = 1 - bid
        if res not in ("yes", "no") or bid <= 0 or ask - bid > 0.01 + 1e-9 or ask - bid <= 0 or not 0.70 - 1e-9 <= p <= 0.98 + 1e-9: continue
        d = dt.date.fromisoformat(day); t = f"KXRAIN-{d:%y}{MONTHS[d.month - 1]}{d:%d}-{city}"
        if t in seen: continue
        seen.add(t); close = int(dt.datetime.combine(d + dt.timedelta(days=1), dt.time(hours[city]), dt.timezone.utc).timestamp()); out.append((t, day, res, round(p, 4), round(1 - ask, 4), close))
    return out


def api(path, params):
    import weather_backtest as wb
    r = wb.kalshi(path, params); return None if not r or "__error__" in r else r


def trades(ticker, a, z):
    """[(time, yes price, contracts, taker side)] between two times, or None if the download failed. Older days live at a second address."""
    got, ok = {}, False
    for path in ("/markets/trades", "/historical/trades"):
        cur = None
        for _ in range(40):
            r = api(path, {"ticker": ticker, "min_ts": a, "max_ts": z, "limit": 1000, **({"cursor": cur} if cur else {})}); time.sleep(0.05)
            if r is None: break
            ok = True
            for t in r.get("trades") or []: got[t["trade_id"]] = (t["created_time"], float(t["yes_price_dollars"]), float(t["count_fp"]), t.get("taker_outcome_side") or t.get("taker_side"))
            cur = r.get("cursor")
            if not cur: break
        if got: break
    return sorted(got.values()) if ok else None


def filled(ts, offer, n):
    """(strict, middle, easy) for an offer to buy NO. Someone buying YES at 1 - offer or higher is trading with our price."""
    y = round(1 - offer, 4); buys = [(p, q) for _, p, q, side in ts if side == "yes"]
    at = sum(q for p, q in buys if p >= y - 1e-9); return any(p > y + 1e-9 for p, _ in buys), at >= LINE + n, at > 0


def count(p): return max(int(10 / p + 1e-9), 1)
def take(s): n = count(s[3]); f = R.fee(n, s[3]); return s[1], n * (s[2] == "no") - n * s[3] - f, n * s[3] + f, s[2] == "no", s[3]


def wait(s, rate):
    n = count(s[4]); f = math.ceil(rate * n * s[4] * (1 - s[4]) * 100 - 1e-9) / 100; return s[1], n * (s[2] == "no") - n * s[4] - f, n * s[4] + f, s[2] == "no", s[4]


def report(S, T, rate):
    """S: signals with a trade history. T: {ticker: trades}."""
    F = {s[0]: filled(T[s[0]], s[4], count(s[4])) for s in S}; L = ["# Waiting instead of paying the asking price: \"no rain\" bets", "", f"Run {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC. {len(S)} markets, {min(s[1] for s in S)} to {max(s[1] for s in S)}. Fake money, $10 a bet, after fees. Fee rate on waiting offers: {rate}.", ""]
    head = ["| | Bets | Won | Average price | Profit | t by day |", "|---|---|---|---|---|---|"]; tk = R.line("Taking (what the bot does now)", [take(s) for s in S]); ways = {}
    for i, k in enumerate(("strict", "middle", "easy")): ways[k] = R.line(f"{'**' if not i else ''}Waiting, {k} fills{'**' if not i else ''}", [wait(s, rate) for s in S if F[s[0]][i]])
    n = sum(F[s[0]][0] for s in S); w = ways["strict"]; ok = n >= 100 and w[1] > 0 and w[3] >= 2 and w[1] > tk[1]
    L += [f"**Verdict: {'PASS (earns a paper version)' if ok else 'NOT PASSED, drop it'}.**", ""] + head + [tk[0]] + [ways[k][0] for k in ways] + ["", "## The catch: did the losers fill more often?", "", "| Fills | Winners that filled | Losers that filled |", "|---|---|---|"]
    W, X = [s for s in S if s[2] == "no"], [s for s in S if s[2] == "yes"]; pc = lambda xs, i: f"{100 * sum(F[s[0]][i] for s in xs) / max(len(xs), 1):.0f}% of {len(xs)}"
    L += [f"| {k} | {pc(W, i)} | {pc(X, i)} |" for i, k in enumerate(("strict", "middle", "easy"))]
    L += ["", "## Taking, on the same markets", ""] + head + [R.line("taking, where waiting filled (strict)", [take(s) for s in S if F[s[0]][0]])[0], R.line("taking, where waiting did not fill", [take(s) for s in S if not F[s[0]][0]])[0]]
    L += ["", "## By month, strict fills", ""] + head
    for m in sorted({s[1][:7] for s in S}): L += [R.line(f"{m} waiting", [wait(s, rate) for s in S if s[1][:7] == m and F[s[0]][0]])[0], R.line(f"{m} taking", [take(s) for s in S if s[1][:7] == m])[0]]
    return "\n".join(L) + "\n", ok


def fee_rate():
    s = (api("/series/KXRAIN", {}) or {}).get("series") or {}; k = str(s.get("fee_type")); print("KXRAIN fee type:", k, s.get("fee_multiplier"))
    if k == "None": raise SystemExit("could not read the fee setting")
    return 0.0175 * float(s.get("fee_multiplier") or 1) if "maker" in k else 0.0


def main(mode):
    S = signals(); print(len(S), "signals"); rate = fee_rate()
    if mode == "check":
        print(R.line("taking", [take(s) for s in S if s[1] <= "2026-12-02"])[0])
        got = {s[0]: trades(s[0], s[5] - 86400, s[5] - 43200) for s in S[::max(len(S) // 12, 1)]}
        for t, x in got.items(): print(t, "FAILED" if x is None else len(x), (x or ["none"])[0])
        if sum(bool(x) for x in got.values()) < 0.6 * len(got): raise SystemExit("CHECK FAILED: trade history is missing")
        print("CHECK OK"); return
    if os.path.exists(OUT): print("Already scored. This test runs once."); return
    T = {}
    for i, s in enumerate(S):
        x = trades(s[0], s[5] - 86400, s[5] - 43200)
        if x is not None: T[s[0]] = x
        if i % 100 == 0: print(f"  {i} of {len(S)}", flush=True)
    if len(T) < 0.98 * len(S): raise SystemExit(f"Not scored: only {len(T)} of {len(S)} downloaded")
    text, _ = report([s for s in S if s[0] in T], T, rate); text += f"\n{sum(not x for x in T.values())} markets had no trades at all in those 12 hours.\n"; open(OUT, "w").write(text); print(text)


if __name__ == "__main__": main(sys.argv[1])
