"""The part that learns. It only WATCHES: it writes down its own odds next to the formula's and Kalshi's, and never bets.

Two small models, refitted from scratch once a day (python3 learner.py), newest data counting most:
  1. How far Bitcoin is likely to move in the time left, from how much it moved over the last 5 minutes to 24 hours,
     the hour of the day and weekends.
  2. The chance of YES, from how far ahead or behind Bitcoin is relative to (1), plus its last 1, 5 and 15 minute moves.
     It starts at the plain formula and only moves away from it as far as the data supports.
Each coin has its own learner. Trained on Coinbase one-minute prices (last 180 days) and on the bot's own scored checks with Kalshi's real results.
Before each refit it is tested on the newest 20% of history, which that test's training never saw: learner_report.md.
Only the Python standard library is used."""
import array, csv, datetime as dt, fcntl, glob, json, math, os, sys, time, urllib.request

DAYS, HALF_LIFE = 180, 45                 # days of history; a 45-day-old window counts half as much as today's
MARKS = (720, 600, 480, 300, 180, 120, 60)
NV, NS = 11, 5                            # inputs to model 1 and model 2
V0 = [0, 0.2, 0.3, 0.3, 0.1, 0.1, 0, 0, 0, 0, 0]   # starting guess, model 1: recent movement carries on
S0 = [0, 1, 0, 0, 0]                               # starting guess, model 2: exactly the formula
CENTER = math.log(1e-7)                   # typical one-minute variance, so inputs are near zero


def cdf(x): return 0.5 * math.erfc(-x / math.sqrt(2))
def logit(p): p = min(max(p, 0.001), 0.999); return math.log(p / (1 - p))
def sigmoid(x): return 1 / (1 + math.exp(-min(max(x, -30), 30)))
def dot(w, x): return sum(a * b for a, b in zip(w, x))


def mix(z):
    """Chance of finishing ahead, z = lead / likely move; blended because the likely move is itself uncertain."""
    return 0.25 * cdf(z / 0.7) + 0.5 * cdf(z) + 0.25 * cdf(z / 1.4)


def vol_inputs(mean_sq, when):
    """mean_sq: average squared one-minute change over the last 5, 15, 60, 240 and 1440 minutes."""
    d = dt.datetime.fromtimestamp(when, dt.timezone.utc); a = 2 * math.pi * (d.hour + d.minute / 60) / 24
    return [1.0] + [math.log(max(v, 1e-10)) - CENTER for v in mean_sq] + \
           [math.sin(a), math.cos(a), math.sin(2 * a), math.cos(2 * a), float(d.weekday() >= 5)]


def likely_move(wv, xv, secs_left):
    """Likely size (as a fraction of price) of the change from now to the final 60-second average."""
    var_min = math.exp(min(max(dot(wv, xv), -7), 7) + CENTER)
    t = secs_left
    return math.sqrt(var_min / 60 * (t - 40 if t >= 60 else t ** 3 / 10800))


def score_inputs(lead, move, back, per_min):
    """lead and back (last 1, 5, 15 minute changes) are fractions of price; per_min is the likely one-minute move."""
    m = [min(max(b / (per_min * math.sqrt(n)), -4), 4) for b, n in zip(back, (1, 5, 15))]
    return [1.0, logit(mix(lead / max(move, 1e-6))), *m]


def odds(weights, secs_left, lead, mean_sq, back, when):
    """(learner's chance of YES, inputs of model 2 to save)"""
    xv = vol_inputs(mean_sq, when); move = likely_move(weights["move"], xv, secs_left)
    xs = score_inputs(lead, move, back, likely_move(weights["move"], xv, 100))
    return sigmoid(dot(weights["odds"], xs)), xs


def mean_squares(cum, i):
    """cum[k] = sum of squared one-minute changes up to minute k."""
    return [(cum[i] - cum[i - n]) / n for n in (5, 15, 60, 240, 1440)]


# ---------------------------------------------------------------- fitting

def solve(A, b):
    n = len(b); M = [r[:] + [v] for r, v in zip(A, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            for c in range(i, n + 1): M[r][c] -= f * M[i][c]
    x = [0.0] * n
    for i in reversed(range(n)): x[i] = (M[i][n] - sum(M[i][c] * x[c] for c in range(i + 1, n))) / M[i][i]
    return x


def fit(rows, n, start, pull, slope):
    """Newton's method; `pull` holds the weights near the starting guess unless the data argues otherwise.
    slope(score, target) -> (gradient, curvature). rows: flat array of [weight, target, inputs...]."""
    w = [float(v) for v in start]; k = n + 2; idx = range(n)
    for _ in range(12):
        g = [pull * (a - b) for a, b in zip(w, start)]; H = [[pull * (i == j) for j in idx] for i in idx]
        for o in range(0, len(rows), k):
            x = rows[o + 2:o + k]; d, h = slope(dot(w, x), rows[o + 1]); d *= rows[o]; h *= rows[o]
            for i in idx:
                g[i] += d * x[i]; hx = h * x[i]; Hi = H[i]
                for j in range(i + 1): Hi[j] += hx * x[j]
        for i in idx:
            for j in range(i): H[j][i] = H[i][j]
        step = solve(H, g); big = max(abs(s) for s in step); f = min(1, 1 / big) if big else 1
        w = [a - f * s for a, s in zip(w, step)]
        if big < 1e-4: break
    if not all(math.isfinite(v) for v in w): raise ValueError("fit did not settle")
    return w


def move_slope(s, r2):
    """Normal likelihood for a change with log-variance s; r2 = squared change, capped so one crash can't rule."""
    e = min(r2 * math.exp(-min(max(s, -9), 9)), 12); return 0.5 * (1 - e), 0.5 * max(e, 0.2)


def odds_slope(s, y):
    p = sigmoid(s); return p - y, max(p * (1 - p), 1e-4)


# ---------------------------------------------------------------- history

def candles(base, coin, start, end):
    q = "granularity=60&start=%s&end=%s" % tuple(dt.datetime.fromtimestamp(t, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") for t in (start, end))
    req = urllib.request.Request(f"{base}/products/{coin}-USD/candles?{q}", headers={"User-Agent": "kalshi-paper-bot/btc15"})
    with urllib.request.urlopen(req, timeout=15) as r: return json.load(r)       # [time, low, high, open, close, volume]


def update_history(data, base, coin):
    """raw/minutes.csv: minute, open, close. Downloads only what is missing. Returns {minute: (open, close)}."""
    path = os.path.join(data, "raw", "minutes.csv"); have = {}
    if os.path.exists(path):
        for line in open(path):
            try: t, o, c = line.split(","); have[int(t)] = (float(o), float(c))
            except ValueError: pass
    now = int(time.time() // 60) * 60; first = now - DAYS * 86400; have = {t: v for t, v in have.items() if t >= first}
    cur = max(have) + 60 if have else first
    if have and min(have) > first + 86400: cur = first
    bad = 0
    while cur < now:
        end = min(cur + 299 * 60, now)
        try:
            for r in candles(base, coin, cur, end):
                if first <= r[0] < now: have[int(r[0])] = (float(r[3]), float(r[4]))
            bad = 0; cur = end + 60
        except Exception as ex:
            bad += 1; time.sleep(2 * bad)
            if bad >= 5: print("learner: history download stopped early:", ex, flush=True); break
        time.sleep(0.15)
    tmp = path + ".tmp"
    with open(tmp, "w") as fh: fh.writelines(f"{t},{o},{c}\n" for t, (o, c) in sorted(have.items()))
    os.replace(tmp, path)
    return have


def windows(have):
    """One entry per 15-minute window and mark: (open time, mark, lead, move to come, result, mean squares, recent moves)."""
    t0, t1 = min(have), max(have); n = (t1 - t0) // 60 + 1
    op, cl, cum, seen = (array.array("d", bytes(8 * n)) for _ in range(4)); last = have[t0][1]
    for i in range(n):
        v = have.get(t0 + 60 * i); o, c = v or (last, last)
        r = math.log(c / last); op[i], cl[i] = o, c
        cum[i] = (cum[i - 1] if i else 0) + r * r; seen[i] = (seen[i - 1] if i else 0) + (v is not None); last = c
    i = ((-t0 // 60) % 15) or 15                                  # index of the first minute of a window
    while i < 1455: i += 15
    while i + 15 <= n:
        if seen[i + 14] - seen[i - 1441] >= 1440:                   # skip stretches with missing minutes
            strike, final = (op[i - 1] + cl[i - 1]) / 2, (op[i + 14] + cl[i + 14]) / 2
            for mark in MARKS:
                j = i + 14 - mark // 60; px = cl[j]                # last minute finished at this mark
                yield (t0 + 60 * i, mark, (px - strike) / px, (final - px) / px, float(final >= strike), mean_squares(cum, j),
                       [math.log(px / cl[j - k]) for k in (1, 5, 15)])
        i += 15


def own_checks(data):
    """The bot's scored checks, with Kalshi's real result."""
    for f in glob.glob(os.path.join(data, "checks", "*.csv")):
        for r in csv.DictReader(open(f, newline="")):
            try: yield int(r["open"]), [float(r[k]) for k in ("lead", "ms5", "ms15", "ms60", "ms240", "ms1440", "m1", "m5", "m15")], int(r["secs_left"]), float(r["result"] == "yes")
            except (KeyError, TypeError, ValueError): pass


def train(ws, own, now, until=None):
    """Fit both models on windows opened before `until`."""
    age = lambda t: 0.5 ** ((now - t) / 86400 / HALF_LIFE)
    a = array.array("d")
    for t, mark, lead, move, y, ms, back in ws:
        if until and t >= until: continue
        a.extend((age(t) / len(MARKS), move ** 2 / ((mark - 40) / 60) / math.exp(CENTER), *vol_inputs(ms, t + 900 - mark)))
    wv = fit(a, NV, V0, 20, move_slope)
    mine = {t for t, *_ in own}; a = array.array("d")
    rows = ((t, mark, lead, y, ms, back) for t, mark, lead, move, y, ms, back in ws if t not in mine)
    real = ((t, s, v[0], y, v[1:6], v[6:9]) for t, v, s, y in own)
    for src in (rows, real):
        for t, mark, lead, y, ms, back in src:
            if until and t >= until: continue
            _, xs = odds(dict(move=wv, odds=S0), mark, lead, ms, back, t + 900 - mark)
            a.extend((age(t) / len(MARKS), y, *xs))
    return dict(move=wv, odds=fit(a, NS, S0, 20, odds_slope))


def main(data, base, coin="BTC"):
    turn = open(os.path.join(os.path.dirname(os.path.abspath(data)), ".learner-turn"), "w")
    fcntl.flock(turn, fcntl.LOCK_EX)              # coins study one at a time, so a small server never runs out of memory
    began = time.time(); have = update_history(data, base, coin); now = time.time()
    if len(have) < 20 * 1440: raise SystemExit("learner: not enough history yet")
    ws = list(windows(have)); own = list(own_checks(data)); opens = sorted({w[0] for w in ws}); cut = opens[int(len(opens) * 0.8)]
    trial = train(ws, own, cut, cut); n = f = l = 0
    for t, mark, lead, move, y, ms, back in ws:
        if t < cut: continue
        plain = mix(lead / math.sqrt(max((ms[1] + ms[2]) / 2, 1e-10) / 60 * (mark - 40)))       # the bot's fixed formula, on minute prices
        n += 1; f += (plain - y) ** 2; l += (odds(trial, mark, lead, ms, back, t + 900 - mark)[0] - y) ** 2
    w = train(ws, own, now); w.update(trained=int(now), windows=len(opens), own_windows=len({o[0] for o in own}))
    if not 0 < odds(w, 300, 0.0, [1e-7] * 5, [0, 0, 0], now)[0] < 1: raise SystemExit("learner: odd result, keeping the old weights")
    path = os.path.join(data, "learner_weights.json")
    with open(path + ".tmp", "w") as fh: json.dump(w, fh)
    os.replace(path + ".tmp", path)
    day = dt.datetime.fromtimestamp(now, dt.timezone.utc).isoformat(timespec="minutes"); hist = os.path.join(data, "learner_history.csv")
    new = not os.path.exists(hist)
    with open(hist, "a", newline="") as fh:
        c = csv.writer(fh)
        if new: c.writerow(["trained", "windows", "own_windows", "test_checks", "test_formula", "test_learner", "odds_weights", "move_weights"])
        c.writerow([day, len(opens), w["own_windows"], n, round(f / n, 5), round(l / n, 5), *(" ".join(f"{v:.4f}" for v in w[k]) for k in ("odds", "move"))])
    with open(os.path.join(data, "learner_report.md"), "w") as fh:
        fh.write(f"# What the learner learned\n\nLast refit {day} UTC on {len(opens):,} windows ({w['own_windows']:,} from this bot's own records). It only watches; it never bets.\n\n"
                 f"Test on the newest 20% of history, unseen in that test's training ({n:,} checks, average miss, lower is better): formula {f / n:.4f}, learner {l / n:.4f}.\n\n"
                 "This test has no Kalshi prices in it. Beating the formula here does not mean beating Kalshi; that is scored live in the summary file.\n")
    print(f"learner: refit on {len(opens)} windows in {time.time() - began:.0f}s; unseen-data miss: formula {f / n:.4f}, learner {l / n:.4f}", flush=True)


if __name__ == "__main__":
    main(*sys.argv[1:4])
