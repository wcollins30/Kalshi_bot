"""The "wait five minutes, then follow a big move" rule from a YouTube video (Bayes Odds, Dec 13, 2026), checked on our own data. No bets.

The rule as the video explains it: with 10 minutes left, compare the coin's distance from the target with a yardstick, the spread of
the last 60 one-minute moves times the square root of 10. If the distance is bigger and Kalshi also has that side as the favorite, buy it at
the ask (under 99c), $10 including fees, hold to the end.
The video never says how big is big enough. It traded 3,272 of 18,701 markets (17.5%), which matches about 1.0 yardstick, so 1.0 is
the rule here. 0.75 and 1.25 are printed for information only.
Written before the run (Dec 29, 2026): the video picked this rule from 612 tries on Bitcoin, so Bitcoin here only checks our copy. ETH
and SOL are the fair test. PASS = ETH and SOL together make money after fees, paying 1 cent more than the saved ask, with t >= 2
counted by day. Only a pass earns a live paper rule. Results: lab/out/follow.md"""
import datetime as dt, math, os, time
import numpy as np
import clues as C


def trades(first, coin, data, big, worse, wait=0):
    T = C.table(first, coin, data); T = T[T[:, C.MARK] == 10]; Q = C.quotes(coin); out = []; seen = 0
    yard = np.sqrt(np.exp(T[:, C.VOLA.start + 2] + C.CENTER)) * math.sqrt(10)
    for r, y in zip(T, yard):
        o = int(r[C.OPEN]); q = Q.get((o, 10))
        if q is None: continue
        seen += 1; up = r[C.LEAD] > 0; mid = (q[0] + q[1]) / 2
        if abs(r[C.LEAD]) < big * y or (mid > 0.5) != up: continue
        q = Q.get((o, 10 - wait))
        if q is None: continue
        ask = q[1] if up else 1 - q[0]
        if ask >= 0.99: continue
        p = ask + worse
        if p >= 1: continue
        n = int(10 / p + 1e-9)
        while n and n * p + C.fee(n, p) > 10: n -= 1
        f = C.fee(n, p); win = q[2] == up; out.append((o // 86400, n * win - n * p - f, n * p + f, win, p))
    return seen, np.array(out, float).reshape(-1, 5)


def line(name, seen, b):
    if len(b) < 20: return f"| {name} | {len(b)} | | | | |"
    pnl = b[:, 1].sum(); t = C.day_t(b[:, 0], b[:, 1])[1]
    return f"| {name} | {len(b)} ({100 * len(b) / max(seen, 1):.0f}%) | {100 * b[:, 3].mean():.1f}% | {100 * b[:, 4].mean():.1f}c | {'-' if pnl < 0 else ''}${abs(pnl):,.0f} ({100 * pnl / b[:, 2].sum():+.1f}%) | {t:+.1f} |"


def main(first, data, out):
    L = ["# \"Wait five minutes, follow a big move\" on our data", "", f"Run {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC. Past prices only; the running bots were not touched.", ""]
    for name, coins in (("Bitcoin (checks our copy; not a fair test)", ("BTC",)), ("ETH", ("ETH",)), ("SOL", ("SOL",)), ("ETH and SOL together (the test)", ("ETH", "SOL"))):
        L += [f"## {name}", "", "| Version | Bets (share of markets) | Won | Average price | Profit | t by day |", "|---|---|---|---|---|---|"]
        for label, k in (("displayed ask", (1.0, 0)), ("1c worse", (1.0, .01)), ("2c worse", (1.0, .02)), ("one minute late", (1.0, 0, 1)), ("smaller moves too (0.75)", (.75, 0)), ("bigger moves only (1.25)", (1.25, 0))):
            xs = [trades(first, c, data, *k) for c in coins]; b = np.vstack([x[1] for x in xs]); L.append(line(label, sum(x[0] for x in xs), b))
        L.append("")
    b = np.vstack([trades(first, c, data, 1.0, .01)[1] for c in ("ETH", "SOL")]); t = C.day_t(b[:, 0], b[:, 1])[1]; ok = b[:, 1].sum() > 0 and t >= 2
    L += [f"**Verdict: {'PASS' if ok else 'NOT PASSED'}.** ETH and SOL together, 1 cent worse: {'-' if b[:, 1].sum() < 0 else ''}${abs(b[:, 1].sum()):,.0f}, t {t:+.1f}. Needed: a profit with t of 2 or more."]
    os.makedirs(out, exist_ok=True); open(os.path.join(out, "follow.md"), "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    end = int(time.time() // 3600) * 3600; begin = end - C.DAYS * 86400
    main(begin, {c: C.filled(*C.candles(c, begin, end)) for c in C.COINS}, os.path.join(C.HERE, "out"))
