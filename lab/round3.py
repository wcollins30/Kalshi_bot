"""Two more one-time tests on past prices. No bets, no keys, no effect on the bots. Written before the first run (Dec 29, 2026).

Test A, quiet coins. Our learner's odds lose to Kalshi's price on BTC, ETH and SOL. Are they good enough where fewer professionals watch?
  Coins   XRP, DOGE, BNB, HYPE, NEAR, ZEC (any that Coinbase doesn't carry is skipped and named).
  Method  the same learner as the live bots, refitted every 7 days on Coinbase prices from before those days only.
  Bets    first moment per window (12, 10, 8, 5, 3, 2 or 1 minutes left) with 5+ points of edge after fees, gap 5c or less, $10.
Test B, the opening call (Will's idea). Do the moves BEFORE a window opens say anything that Kalshi's price one minute in has missed?
  Coins   ETH and SOL (BTC has no saved early quotes).
  Method  learn from Coinbase prices alone, on earlier days only and refitted every 7 days, how much the coin's last 15, 60 and 240
          minutes, Bitcoin's last 15 and the time of day change the odds beyond the lead at 14 minutes left. Then nudge Kalshi's
          own odds at 14 minutes left by exactly that much. Kalshi's prices are never used for learning, so every quote is unseen.
  Bets    2+ points of edge after fees, gap 5c or less, $10.
  Not tested as a bet: the head start (the target is the average of the minute before the open). By arithmetic it is worth at most
  about 4 points, and fees, the gap and 1 cent of slippage cost about the same. A table shows it for information.
PASS, each test once, its coins together: 100+ bets, a profit after fees paying 1 cent more than the saved ask, t >= 2.5 by day.
Single coins and the accuracy tables are information only. A pass earns a live paper rule; anything else is dropped. No second version.
Results: lab/out/round3.md"""
import datetime as dt, math, os, time
import numpy as np
import clues as C

QUIET, OPENING, SPAN = ("XRP", "DOGE", "BNB", "HYPE", "NEAR", "ZEC"), ("ETH", "SOL"), 110
C.QUOTES.update({c: f"short15/quotes/KX{c}15M.csv.gz" for c in QUIET})


def bets(R, p, need, worse):
    """First moment per window with enough edge at the saved ask, paid for at `worse` more: (day, profit, cost, won)."""
    seen, out = set(), []
    for k in np.lexsort((-R["mark"], R["open"])):
        o = R["open"][k]
        if o in seen or R["ask"][k] - R["bid"][k] > 0.05 + 1e-9: continue
        for win, ask, chance in ((R["y"][k], R["ask"][k], p[k]), (1 - R["y"][k], 1 - R["bid"][k], 1 - p[k])):
            if not 0.05 <= ask <= 0.95: continue
            n = max(int(10 / ask + 1e-9), 1)
            if chance - ask - C.fee(n, ask) / n < need: continue
            pay = ask + worse; n = max(int(10 / pay + 1e-9), 1); f = C.fee(n, pay)
            seen.add(o); out.append((o // 86400, n * win - n * pay - f, n * pay + f, win)); break
    return np.array(out, float).reshape(-1, 4)


def join(T, Q):
    """Rows that have a saved quote, with Kalshi's own result."""
    keep = np.array([(int(o), int(m)) in Q for o, m in T[:, :2]], bool); T = T[keep]
    q = np.array([Q[int(o), int(m)] for o, m in T[:, :2]], float).reshape(-1, 3)
    return T, dict(open=T[:, C.OPEN], mark=T[:, C.MARK], y=q[:, 2], bid=q[:, 0], ask=q[:, 1])


def quiet(first, coin, data):
    T = C.table(first, coin, data); T = T[np.argsort(T[:, C.OPEN], kind="stable")]; day = T[:, C.OPEN] // 86400
    K, R = join(T, C.quotes(coin)); d = R["open"] // 86400; p = np.full(len(K), np.nan)
    if not len(K): return R, p
    for a in range(int(d.min()), int(d.max()) + 1, 7):
        tr, te = T[day < a], (d >= a) & (d < a + 7)
        if te.any() and len(tr) > 5000: wv, wo = C.fit(tr, a * 86400); p[te] = C.sig(C.odds_inputs(K[te], wv, False, False) @ wo)
    ok = ~np.isnan(p); return {k: v[ok] for k, v in R.items()}, p[ok]


def opening(first, coin, data):
    old = C.MARKS; C.MARKS = (14,)
    try: T = C.table(first, coin, data)
    finally: C.MARKS = old
    T = T[np.argsort(T[:, C.OPEN], kind="stable")]; o, c, _, _ = data[coin]; b = data["BTC"][1]; i = ((T[:, C.OPEN] - first) // 60).astype(int)
    r = lambda x, k: np.log(x[i - 1] / x[i - 1 - k]); vol = lambda x: np.array([np.sqrt(np.mean(np.diff(np.log(x[j - 241:j])) ** 2)) for j in i]) + 1e-7
    vc, vb = vol(c), vol(b); head = np.log(c[i - 1] / ((o[i - 1] + c[i - 1]) / 2)) / vc; h = 2 * np.pi * (T[:, C.OPEN] % 86400) / 86400
    X = np.clip(np.column_stack([np.ones(len(i)), *[r(c, k) / (vc * math.sqrt(k)) for k in (15, 60, 240)], r(b, 15) / (vb * math.sqrt(15)), np.sin(h), np.cos(h)]), -4, 4)
    lead = C.logit(C.mix(T[:, C.LEAD] / (vc * math.sqrt(C.eff(14) / 60)))); day = T[:, C.OPEN] // 86400
    Q = C.quotes(coin); has = np.array([(int(x), 14) in Q for x in T[:, C.OPEN]], bool); K, R = join(T, Q); d = R["open"] // 86400
    base = C.logit((R["bid"] + R["ask"]) / 2); p = np.full(len(K), np.nan); w = np.zeros(X.shape[1])
    for a in range(int(d.min()), int(d.max()) + 1, 7):
        tr, te = day < a, (d >= a) & (d < a + 7)
        if tr.sum() < 2000 or not te.any(): continue
        def slope(x, t=tr): q = C.sig(x + lead[t]); return q - T[t, C.Y], np.maximum(q * (1 - q), 1e-4)
        w = C.newton(X[tr], np.ones(tr.sum()), np.zeros(X.shape[1]), 200, slope); p[te] = C.sig(X[has][te] @ w + base[te])
    ok = ~np.isnan(p); return {k: v[ok] for k, v in R.items()}, p[ok], head[has][ok], w


def row(name, b):
    if len(b) < 20: return f"| {name} | {len(b)} | | | |"
    m = b[:, 1].sum(); return f"| {name} | {len(b)} | {100 * b[:, 3].mean():.0f}% | {'-' if m < 0 else ''}${abs(m):,.0f} ({100 * m / b[:, 2].sum():+.1f}%) | {C.day_t(b[:, 0], b[:, 1])[1]:+.1f} |"


def verdict(b):
    m, t = (b[:, 1].sum(), C.day_t(b[:, 0], b[:, 1])[1]) if len(b) > 5 else (0, 0)
    return f"**Verdict: {'PASS' if len(b) >= 100 and m > 0 and t >= 2.5 else 'NOT PASSED'}.** {len(b)} bets, {'-' if m < 0 else ''}${abs(m):,.0f} paying 1 cent more, t {t:+.1f}. Needed: 100+ bets and a profit with t of 2.5 or more."


def report(got, need):
    """Accuracy per coin, then bets per coin and together."""
    L = ["| Coin | Windows | Our miss | Kalshi's miss | Ours better by | t |", "|---|---|---|---|---|---|"]
    for c, (R, p) in got.items():
        mid = (R["bid"] + R["ask"]) / 2; e, k = (p - R["y"]) ** 2, (mid - R["y"]) ** 2; m, t = C.day_t(R["open"] // 86400, k - e)
        L.append(f"| {c} | {len(np.unique(R['open'])):,} | {e.mean():.5f} | {k.mean():.5f} | {100 * m / k.mean():+.2f}% | {t:+.1f} |")
    L += ["", "| Paying 1 cent more | Bets | Won | Profit | t by day |", "|---|---|---|---|---|"]; B = {c: bets(R, p, need, .01) for c, (R, p) in got.items()}
    L += [row(c, b) for c, b in B.items()]; both = np.vstack(list(B.values()))
    return L + [row("**Together (the test)**", both), row("Together at the saved ask", np.vstack([bets(R, p, need, 0) for R, p in got.values()])), "", verdict(both), ""]


def main(first, data, out, missing=()):
    L = ["# Quiet coins, and the opening minute", "", f"Run {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC. Past prices only; the running bots were not touched.", "", "## A. Quiet coins: our learner against Kalshi's price", ""]
    got = {c: quiet(first, c, data) for c in QUIET if c in data}; short = [c for c, (R, _) in got.items() if len(np.unique(R["open"])) < 200]; got = {c: g for c, g in got.items() if c not in short}
    if missing or short: L += [f"Skipped, not enough Coinbase data: {', '.join([*missing, *short])}.", ""]
    L += report(got, .05) if got else ["Nothing to test.", ""]
    L += ["## B. The opening call: Kalshi's odds one minute in, nudged by what came before", ""]; full = {c: opening(first, c, data) for c in OPENING}
    L += report({c: x[:2] for c, x in full.items()}, .02)
    L += ["Head start by size (ETH and SOL, unseen days): does the side with the head start win more than Kalshi's price says?", "", "| Head start | Windows | Kalshi's price for that side | Won |", "|---|---|---|---|"]
    h = np.concatenate([x[2] for x in full.values()]); y = np.concatenate([x[0]["y"] for x in full.values()]); mid = np.concatenate([(x[0]["bid"] + x[0]["ask"]) / 2 for x in full.values()]); up = h > 0
    y, mid = np.where(up, y, 1 - y), np.where(up, mid, 1 - mid)
    for name, a, z in (("small", 0, .3), ("medium", .3, .8), ("big", .8, 99)):
        s = (abs(h) >= a) & (abs(h) < z)
        if s.any(): L.append(f"| {name} | {s.sum():,} | {100 * mid[s].mean():.1f}% | {100 * y[s].mean():.1f}% |")
    L += ["", "Weights (lean, last 15, 60, 240 minutes, Bitcoin's last 15, time of day): " + "; ".join(f"{c}: " + " ".join(f"{v:.3f}" for v in x[3]) for c, x in full.items()), "",
          "Limits: one saved quote a minute; targets estimated from Coinbase; quiet coins have minutes with no Coinbase trades, where the last price is carried forward."]
    os.makedirs(out, exist_ok=True); open(os.path.join(out, "round3.md"), "w").write("\n".join(L) + "\n"); print("\n".join(L))


def load(coin, begin, end):
    o, c, v, real = C.filled(*C.candles(coin, begin, end)); i = np.arange(len(real))
    return o, c, v, i - np.maximum.accumulate(np.where(real, i, -999)) < 5          # quiet coins: fine if something traded in the last 5 minutes


if __name__ == "__main__":
    end = int(time.time() // 3600) * 3600; begin = end - SPAN * 86400; data, missing = {}, []
    for coin in ("BTC", *OPENING, *QUIET):
        try: data[coin] = load(coin, begin, end)
        except (SystemExit, ValueError, IndexError) as ex:
            if coin not in QUIET: raise
            missing.append(coin); print("skipped", coin, ex)
    main(begin, data, os.path.join(C.HERE, "out"), missing)
