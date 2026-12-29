"""Do new clues make the 15-minute learners better? One experiment on past data. No bets, no keys, no effect on the bots.

Everything below was fixed before the first run (Dec 29, 2026):
  Data     180 days of Coinbase one-minute prices and volume for BTC, ETH, SOL; Kalshi quotes already saved in the repo.
  Versions base          today's learner (same inputs)
           +bitcoin      ETH and SOL only: Bitcoin's last 1 and 5 minute moves, and its move since the window opened
           +volume       recent trading volume, for how far the coin may move and for how much to trust its lead and direction
           +both         bitcoin and volume together (BTC: same as +volume)
           kalshi-first  starts from Kalshi's own odds, then may adjust them with the base clues (+bitcoin for ETH and SOL)
  Test     five steps forward in time: train on everything before, test on the next 12% of days, never the reverse.
  Grade    average miss (Brier) on the same moments; t counted by day, so one odd day can't decide it.
  Helps    only if lower miss with t >= 2.5 (stricter than 2, because about a dozen comparisons are made).
  Money    kalshi-first also paper-bets: first moment per window with 5+ points of edge after fees, $10, at the saved ask.
Results: lab/out/clues.md"""
import csv, datetime as dt, gzip, json, math, os, sys, time, urllib.request
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..")
COINS = ("BTC", "ETH", "SOL"); DAYS, HALF_LIFE = 180, 45
MARKS = (12, 10, 8, 5, 3, 2, 1); CENTER = math.log(1e-7)
QUOTES = {"BTC": "crypto/results/late_favorite/KXBTC15M/quotes.csv.gz", "ETH": "short15/quotes/KXETH15M.csv.gz", "SOL": "short15/quotes/KXSOL15M.csv.gz"}


def candles(coin, first, last):
    """Arrays over every minute: open, close, volume, and whether the minute really had data."""
    n = (last - first) // 60; o, c, v = (np.full(n, np.nan) for _ in range(3)); cur = first; bad = 0
    f = lambda t: dt.datetime.fromtimestamp(t, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    while cur < last:
        url = f"https://api.exchange.coinbase.com/products/{coin}-USD/candles?granularity=60&start={f(cur)}&end={f(min(cur + 299 * 60, last - 60))}"
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "kalshi-paper-bot/lab"}), timeout=20) as r: rows = json.load(r)
            for t, lo, hi, op, cl, vol in rows:
                i = (int(t) - first) // 60
                if 0 <= i < n: o[i], c[i], v[i] = op, cl, vol
            cur += 300 * 60; bad = 0
        except (OSError, ValueError) as ex:
            bad += 1; time.sleep(2 * bad)
            if bad > 6: raise SystemExit(f"{coin} download failed: {ex}")
        time.sleep(0.13)
    return o, c, v


def filled(o, c, v):
    real = ~np.isnan(c); idx = np.maximum.accumulate(np.where(real, np.arange(len(c)), 0)); c = c[idx]
    o = np.where(np.isnan(o), c, o); start = np.argmax(real); c[:start], o[:start] = c[start], o[start]
    return o, c, np.nan_to_num(v), real


cdf = np.vectorize(lambda x: 0.5 * math.erfc(-x / math.sqrt(2)))
def logit(p): p = np.clip(p, 0.001, 0.999); return np.log(p / (1 - p))
def sig(x): return 1 / (1 + np.exp(-np.clip(x, -30, 30)))
def mix(z): return 0.25 * cdf(z / 0.7) + 0.5 * cdf(z) + 0.25 * cdf(z / 1.4)


def table(first, coin, data):
    """One row per window and moment, with everything that was known at that moment."""
    o, c, v, real = data[coin]; n = len(c); r = np.diff(np.log(c), prepend=np.log(c[0])); cum = np.cumsum(r * r); cv = np.cumsum(v); cr = np.cumsum(real)
    b = np.log(data["BTC"][1]); rb = np.diff(b, prepend=b[0]); cumb = np.cumsum(rb * rb)
    i = np.arange(1455 + (-(first // 60 + 1455)) % 15, n - 15, 15); i = i[(cr[i + 14] - cr[i - 1441]) >= 1430]
    strike, final = (o[i - 1] + c[i - 1]) / 2, (o[i + 14] + c[i + 14]) / 2; out = []
    for m in MARKS:
        j = i + 14 - m; px = c[j]; ms = [(cum[j] - cum[j - k]) / k for k in (5, 15, 60, 240, 1440)]
        vol = [np.log((cv[j] - cv[j - k]) / k + 1e-9) - np.log((cv[j] - cv[j - 1440]) / 1440 + 1e-9) for k in (5, 60)]
        when = first + 60 * (j + 1); h = 2 * np.pi * (when % 86400) / 86400; wk = ((when // 86400 + 3) % 7 >= 5).astype(float)
        jumps = np.log(np.maximum((cumb[j] - cumb[j - 60]) / 60, 1e-10))
        out.append(np.column_stack([first + 60 * i, np.full(len(i), m), (px - strike) / px, (final - px) / px, final >= strike,
            *[np.log(np.maximum(x, 1e-10)) - CENTER for x in ms], np.sin(h), np.cos(h), np.sin(2 * h), np.cos(2 * h), wk,
            *[np.log(px / c[j - k]) for k in (1, 5, 15)], *[np.clip(x, -4, 4) for x in vol],
            *[b[j] - b[j - k] for k in (1, 5)], b[j] - b[i - 1], np.exp(jumps / 2)]))
    return np.vstack(out)


OPEN, MARK, LEAD, MOVE, Y = 0, 1, 2, 3, 4; VOLA, BACK, VOLUME, BTCM, BTCJ = slice(5, 15), slice(15, 18), slice(18, 20), slice(20, 23), 23


def newton(X, w, start, pull, slope):
    b = start.astype(float).copy()
    for _ in range(25):
        d, h = slope(X @ b); g = pull * (b - start) + X.T @ (w * d); H = pull * np.eye(len(b)) + (X * (w * h)[:, None]).T @ X
        s = np.linalg.solve(H, g); big = abs(s).max(); b -= s * min(1, 1 / big if big else 1)
        if big < 1e-5: break
    return b


def move_inputs(T, volume): return np.column_stack([np.ones(len(T)), T[:, VOLA], *([T[:, VOLUME]] if volume else [])])


def eff(mark): s = mark * 60.0; return np.where(s >= 60, s - 40, s ** 3 / 10800)


def odds_inputs(T, wv, bitcoin, volume, kalshi=None):
    lv = np.clip(move_inputs(T, volume) @ wv, -7, 7) + CENTER; one = np.sqrt(np.exp(lv)); move = one * np.sqrt(eff(T[:, MARK]) / 60)
    lead = logit(mix(T[:, LEAD] / np.maximum(move, 1e-6))); back = np.clip(T[:, BACK] / (one[:, None] * np.sqrt([1, 5, 15])), -4, 4)
    cols = [np.ones(len(T)), lead, back]
    if bitcoin:
        since = np.maximum(15 - T[:, MARK], 1); cols.append(np.clip(T[:, BTCM] / (T[:, [BTCJ]] * np.sqrt(np.column_stack([np.ones(len(T)), np.full(len(T), 5), since]))), -4, 4))
    if volume: cols.append(np.column_stack([lead * T[:, 18], back[:, 1] * T[:, 18]]))
    if kalshi is not None: cols.append(logit(kalshi) - 0 * lead)
    return np.column_stack(cols)


def fit(T, now, bitcoin=False, volume=False, kalshi=None, wv=None):
    w = 0.5 ** ((now - T[:, OPEN]) / 86400 / HALF_LIFE) / len(MARKS)
    if wv is None:
        X = move_inputs(T, volume); r2 = T[:, MOVE] ** 2 / (eff(T[:, MARK]) / 60) / math.exp(CENTER); s0 = np.zeros(X.shape[1]); s0[1:6] = 0.2, 0.3, 0.3, 0.1, 0.1
        def slope(s): e = np.minimum(r2 * np.exp(-np.clip(s, -9, 9)), 12); return 0.5 * (1 - e), 0.5 * np.maximum(e, 0.2)
        wv = newton(X, w, s0, 20, slope)
    X = odds_inputs(T, wv, bitcoin, volume, kalshi); s0 = np.zeros(X.shape[1]); s0[-1 if kalshi is not None else 1] = 1
    def slope(s): p = sig(s); return p - T[:, Y], np.maximum(p * (1 - p), 1e-4)
    return wv, newton(X, w, s0, 20 if kalshi is None else 5, slope)


def day_t(day, diff):
    """Average difference and its t, one number per day."""
    u, k = np.unique(day, return_inverse=True); s = np.bincount(k, diff); n = np.bincount(k); m = diff.mean(); z = s - m * n
    return m, m / (math.sqrt((z ** 2).sum()) / len(diff) + 1e-15)


def quotes(coin):
    out = {}
    with gzip.open(os.path.join(ROOT, QUOTES[coin]), "rt") as fh:
        for r in csv.DictReader(fh):
            try: b, a = float(r["yes_bid"]), float(r["yes_ask"])
            except ValueError: continue
            if 0 < a and a - b <= 0.10 and r["result"] in ("yes", "no"):
                close = dt.datetime.fromisoformat(r["close"]).timestamp(); out[int(close) - 900, int(r["mins_left"])] = (b, a, r["result"] == "yes")
    return out


def fee(c, p): return math.ceil(0.07 * c * p * (1 - p) * 100 - 1e-9) / 100


def money(rows, p):
    """First moment per window with 5+ points of edge: (day, profit, cost)."""
    seen, out = set(), []
    for k in np.lexsort((-rows["mark"], rows["open"])):
        o = rows["open"][k]
        if o in seen: continue
        for win, price, chance in ((rows["y"][k], rows["ask"][k], p[k]), (1 - rows["y"][k], 1 - rows["bid"][k], 1 - p[k])):
            if not 0.05 <= price <= 0.95: continue
            c = max(int(10 / price + 1e-9), 1); f = fee(c, price)
            if chance - price - f / c >= 0.05: seen.add(o); out.append((o // 86400, c * win - c * price - f, c * price + f)); break
    return np.array(out) if out else np.zeros((0, 3))


def main(first, data, out):
    L = ["# Do new clues help the 15-minute learners?", "", f"Run {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC on {DAYS} days of past prices. Paper research only; the running bots were not touched.",
         "Average miss: lower is better. t compares each version with the one named, counted by day; 2.5 or more counts as real help.", ""]; res = {}
    for coin in COINS:
        T = table(first, coin, data); T = T[np.argsort(T[:, OPEN], kind="stable")]; days = np.unique(T[:, OPEN] // 86400); edges = days[(len(days) * np.array([.4, .52, .64, .76, .88])).astype(int)].tolist() + [days[-1] + 1]
        vers = {"base": {}, **({"+bitcoin": dict(bitcoin=True)} if coin != "BTC" else {}), "+volume": dict(volume=True), **({"+both": dict(bitcoin=True, volume=True)} if coin != "BTC" else {})}
        got = {k: [] for k in vers}; tests = []; Q = quotes(coin); kf = {k: [] for k in ("open", "mark", "y", "bid", "ask", "base", "kfirst")}; last = {}
        has = np.array([(int(o), int(m)) in Q for o, m in T[:, :2]]); q = np.array([Q.get((int(o), int(m)), (np.nan, np.nan, 0)) for o, m in T[:, :2]], float)
        for a, z in zip(edges, edges[1:]):
            d = T[:, OPEN] // 86400; tr, te = d < a, (d >= a) & (d < z); now = a * 86400; tests.append(T[te])
            for k, o in vers.items():
                wv, wo = fit(T[tr], now, **o); p = sig(odds_inputs(T[te], wv, o.get("bitcoin"), o.get("volume")) @ wo); got[k].append(p); last[k] = wo
                if k == "base": base_wv, base_p = wv, p
            K = T.copy(); K[:, Y] = np.where(has, q[:, 2], K[:, Y]); mid = (q[:, 0] + q[:, 1]) / 2; bt = coin != "BTC"; s1, s2 = tr & has, te & has
            if s1.sum() > 2000 and s2.sum() > 200:
                _, wo = fit(K[s1], now, bitcoin=bt, kalshi=mid[s1], wv=base_wv); last["kalshi-first"] = wo
                kf["kfirst"].append(sig(odds_inputs(K[s2], base_wv, bt, False, mid[s2]) @ wo)); kf["base"].append(base_p[has[te]])
                for k, x in (("open", K[s2, OPEN]), ("mark", K[s2, MARK]), ("y", K[s2, Y]), ("bid", q[s2, 0]), ("ask", q[s2, 1])): kf[k].append(x)
        E = np.vstack(tests); y, day = E[:, Y], E[:, OPEN] // 86400; err = {k: (np.concatenate(v) - y) ** 2 for k, v in got.items()}
        L += [f"## {coin}: {len(np.unique(E[:, OPEN])):,} unseen windows", "", "| Version | Average miss | Better than base by | t | Helps? |", "|---|---|---|---|---|"]; res[coin] = {}
        for k in vers:
            m, t = day_t(day, err["base"] - err[k]) if k != "base" else (0, 0)
            L.append(f"| {k} | {err[k].mean():.5f} | " + ("| | |" if k == "base" else f"{m / err['base'].mean() * 100:+.2f}% | {t:+.1f} | {'YES' if t >= 2.5 else 'worse' if t <= -2.5 else 'no'} |")); res[coin][k] = [float(err[k].mean()), float(t)]
        if kf["y"]:
            R = {k: np.concatenate(v) for k, v in kf.items()}; mid = (R["bid"] + R["ask"]) / 2; e = lambda p: (p - R["y"]) ** 2; d = R["open"] // 86400
            L += ["", f"Against Kalshi's saved prices ({len(np.unique(R['open'])):,} unseen windows):", "", "| Odds from | Average miss | Better than Kalshi by | t | Beats Kalshi? | Paper bets | Profit |", "|---|---|---|---|---|---|---|", f"| Kalshi's price | {e(mid).mean():.5f} | | | | | |"]
            for k, p in (("base", R["base"]), ("kalshi-first", R["kfirst"])):
                m, t = day_t(d, e(mid) - e(p)); b = money(R, p); pt = day_t(b[:, 0], b[:, 1])[1] if len(b) > 5 else 0
                L.append(f"| {k} | {e(p).mean():.5f} | {m / e(mid).mean() * 100:+.2f}% | {t:+.1f} | {'YES' if t >= 2.5 else 'worse' if t <= -2.5 else 'no'} | {len(b)} | ${b[:, 1].sum():,.0f} ({100 * b[:, 1].sum() / max(b[:, 2].sum(), 1):+.1f}%, t {pt:+.1f}) |")
                res[coin]["vs_kalshi " + k] = [float(e(p).mean()), float(e(mid).mean()), float(t), len(b), float(b[:, 1].sum())]
        L += ["", "Final odds weights: " + "; ".join(f"{k}: " + " ".join(f"{x:.3f}" for x in v) for k, v in last.items()), ""]
    L += ["Order of odds weights: lean, lead, last 1, 5, 15 minutes; then Bitcoin's last 1 and 5 minutes and its move since the window opened; then volume with lead and with direction; Kalshi's odds last.",
          "Limits: saved quotes are one per minute and assume a $10 bet fills at the ask. Strikes are estimated from Coinbase, except that Kalshi's real results are used wherever quotes exist."]
    os.makedirs(out, exist_ok=True); open(os.path.join(out, "clues.md"), "w").write("\n".join(L) + "\n"); json.dump(res, open(os.path.join(out, "clues.json"), "w"), indent=1); print("\n".join(L))
    return res


if __name__ == "__main__":
    end = int(time.time() // 3600) * 3600; begin = end - DAYS * 86400
    main(begin, {c: filled(*candles(c, begin, end)) for c in COINS}, os.path.join(HERE, "out"))
