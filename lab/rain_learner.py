"""Can a learner pick better "no rain" bets? One test on past data. No bets, no keys, no effect on any bot.

An earlier rain model (backtest/rain_model.py) trained on a few weeks to months of 2026 and lost 6.7%. This one trains on years.
Everything below was fixed on Dec 30, 2026, before any score was seen:
  Learns    the chance of rain at each KXRAIN station from saved National Weather Service forecasts (GFS MOS and the National Blend, Iowa State
            archive, Mar 2020 on) against the official station climate reports. It never sees a Kalshi price or a bet.
  No peeking  only the forecast runs from 18-19 UTC the day before, at least 10 hours before the bet (24 hours before close). For each test month
            it trains only on days before that month.
  Odds      average of a plain weighted model and small boosted trees. Settings are not tuned after seeing results.
  Test      every settled KXRAIN market with a saved quote 24 hours before close, Jul 15 - Dec 28, 2026.
  Bet       "no rain" at 70-98c, gap 5c or less, when learner's chance minus price minus fee is 3+ points. $10, held to the end.
  PASS      all three: 100+ bets; a profit after fees paying 1 cent more, with t >= 2 by day; and a better return than buying every
            "no rain" at 70-98c with a gap of 5c or less. A pass earns a watch-only learner beside the norain bot, nothing more.
  Known limits  these days were used by earlier rain ideas (one of them, "forecast much drier than the price", is close to this), so a pass
            still needs live proof. The bot's own rule (1c gap) is shown split by the learner for information only.
Fixed Dec 30 before anything was scored: the first run asked the archive for too many stations at once and got nothing (download code only).
Usage: python lab/rain_learner.py check | score"""
import csv, datetime as dt, glob, gzip, io, json, math, os, re, sys, time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import numpy as np

H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, ".."); Q = os.path.join(ROOT, "scanner", "out"); OUT = os.path.join(H, "out")
sys.path.insert(0, os.path.join(ROOT, "scanner"))
FIRST, LAST = dt.date(2020, 3, 1), dt.date(2026, 12, 28); IEM = "https://mesonet.agron.iastate.edu"; MODELS = ("GFS", "NBS"); D1 = dt.timedelta(days=1)
NAMES = ["any", "max", "mean", "w1", "w2", "w3", "w4", "p12", "amount", "thunder", "dew", "spread"]


def get(url, params, tries=5):
    import requests
    for k in range(tries):
        try:
            r = requests.get(url, params=params, timeout=90, headers={"User-Agent": "rain research, github.com/wcollins30/Kalshi_bot"})
            if r.status_code == 200: return r.text
            if r.status_code in (404, 422): return ""
        except requests.RequestException: pass
        time.sleep(4 * (k + 1))
    return None


def num(x):
    m = re.match(r"\s*(-?\d+(\.\d+)?)", str(x or "")); v = float(m.group(1)) if m else math.nan
    return v if v > -80 else math.nan


def stations():
    from rain_forecast import STATIONS
    return {c: ("K" + s, la, lo) for c, (s, la, lo) in STATIONS.items()}


def quotes():
    """[(day, city, result, bid, ask)] 24 hours before close, and each city's midnight in UTC."""
    rows, hr = [], defaultdict(Counter)
    for f in sorted(glob.glob(os.path.join(Q, "rain_quotes_*.csv"))):
        for r in csv.DictReader(open(f, newline="")):
            hr[r["city"]][int(r["close"]) % 86400 // 3600] += 1
            if r["bid24"] and r["ask24"]: rows.append((r["day"], r["city"], r["result"], float(r["bid24"]), float(r["ask24"])))
    for r in csv.DictReader(open(os.path.join(Q, "rain_midday_quotes.csv"), newline="")):
        h = {int(x.split(":")[0]): x.split(":")[1:] for x in r["hourly"].split()}; k = next((k for k in (24, 25, 26) if k in h), None)
        if k: rows.append((r["day"], r["city"], r["result"], float(h[k][0]), float(h[k][1])))
    return rows, {c: v.most_common(1)[0][0] for c, v in hr.items()}


def run_time(model, day):
    """The one forecast run used for this day: 18 or 19 UTC the day before."""
    return dt.datetime.combine(day - D1, dt.time(19 if model == "NBS" and day - D1 < dt.date(2026, 5, 5) else 18))


def pull_runs(days, codes):
    """{(model, day): {station: numbers}} and the count of failed downloads. One bulk request per station, forecast system and year."""
    want = {m: {f"{run_time(m, d):%Y-%m-%d %H:%M}": d for d in days} for m in MODELS}; years = sorted({(d - D1).year for d in days})
    def one(job):
        s, m, y = job; ds = [d for d in days if (d - D1).year == y]
        txt = get(f"{IEM}/cgi-bin/request/mos.py", {"station": s, "model": m, "sts": f"{ds[0] - D1}T00:00Z", "ets": f"{ds[-1]}T00:00Z", "format": "csv"})
        if txt is None: return job, None
        got = defaultdict(list)
        for r in csv.DictReader(io.StringIO(txt)):
            d = want[m].get((r.get("runtime") or "")[:16].replace("T", " "))
            if d and r.get("ftime"): got[d].append((dt.datetime.fromisoformat(r["ftime"][:16].replace(" ", "T")), r))
        return job, {d: features(v, d, codes[s]) for d, v in got.items()}
    out, bad = defaultdict(dict), 0
    with ThreadPoolExecutor(3) as ex:
        for i, ((s, m, _), got) in enumerate(ex.map(one, [(s, m, y) for y in years for s in codes for m in MODELS])):
            if got is None: bad += 1
            for d, v in (got or {}).items(): out[(m, d)][s] = v
            if i % 50 == 0: print(f"  {i} downloads, {bad} failed", flush=True)
    return out, bad


def features(rows, day, midnight):
    """12 numbers for one station, day and forecast system. midnight = the hour (UTC) the station's day starts."""
    a = dt.datetime.combine(day, dt.time(midnight)); z = a + D1; six = {}; p12 = []; amt = []; th = []; dew = []; sp = []
    for t, r in rows:
        if a < t <= z + dt.timedelta(hours=6) and t.hour % 6 == 0:
            share = (min(t, z) - max(t - dt.timedelta(hours=6), a)).total_seconds() / 21600
            if share > 0:
                p = num(r.get("p06"))
                if not math.isnan(p): six[t] = (p / 100, share)
                amt.append(num(r.get("q06")) * share); th.append(num(r.get("t06") or r.get("t06_1")))
            if a < t - dt.timedelta(hours=6) < z: p12.append(num(r.get("p12")))
        if a <= t <= z: dew.append(num(r.get("dpt"))); sp.append(num(r.get("tmp")) - num(r.get("dpt")))
    f = lambda v, g: (lambda w: float(g(w)) if w else math.nan)([x for x in v if not math.isnan(x)])
    main = [six[t][0] for t in sorted(six) if six[t][1] >= 0.5]
    return [1 - math.prod(1 - p * s for p, s in six.values()) if len(main) >= 3 else math.nan, max(main, default=math.nan), f(main, np.mean)] + (main + [math.nan] * 4)[:4] + \
           [f(p12, max) / 100, f(amt, sum), f(th, max), f(dew, np.mean), f(sp, np.mean)]


def pull_truth(codes, years):
    """{(station, 'YYYY-MM-DD'): inches, 'T' or None} from the official daily climate reports."""
    def one(j):
        t = get(f"{IEM}/json/cli.py", {"station": j[0], "year": j[1]}); return j, None if not t else json.loads(t)["results"]
    out, bad = {}, []
    with ThreadPoolExecutor(3) as ex:
        for j, rs in ex.map(one, [(s, y) for s in codes for y in years]):
            if rs is None: bad.append(j)
            for r in rs or []: out[(j[0], r["valid"][:10])] = r.get("precip")
    return out, bad


def wet(v):
    if v == "T": return 0
    try: return None if v in (None, "M") else int(float(v) > 0)
    except ValueError: return None


# ---------- the learner ----------
def sig(z): return 1 / (1 + np.exp(-np.clip(z, -30, 30)))
def logit(p): p = np.clip(p, 0.002, 0.998); return np.log(p / (1 - p))


def table(runs, truth, st, mid, days):
    """keys, X, y. y is nan where the station report is missing."""
    K, X, Y = [], [], []; none = [math.nan] * len(NAMES)
    for d in days:
        yr = 2 * math.pi * d.timetuple().tm_yday / 365.25
        for c, (s, la, lo) in st.items():
            g, n = (runs.get((m, d), {}).get(s, none) for m in MODELS)
            if math.isnan(n[0]) and math.isnan(g[0]): continue
            w = wet(truth.get((s, d.isoformat()))); K.append((d.isoformat(), c)); Y.append(math.nan if w is None else w)
            X.append(g + n + [np.nanmean([g[0], n[0]]), abs(g[0] - n[0]), la, lo, math.sin(yr), math.cos(yr), 0.0])
    return K, np.array(X, float), np.array(Y, float)


def climate(K, X, Y, tr):
    """Last column: how often it rained in this city and month, from training days only."""
    a, b = defaultdict(float), defaultdict(float)
    for i in np.flatnonzero(tr): k = (K[i][1], K[i][0][5:7]); a[k] += Y[i]; b[k] += 1
    X = X.copy(); X[:, -1] = [(a[(c, d[5:7])] + 3) / (b[(c, d[5:7])] + 10) for d, c in K]; return X


def plain(X):
    """Inputs for the weighted model: chances as log-odds, blanks filled from the other forecast system, then by the average."""
    n = len(NAMES); Z = X.copy(); g, b = Z[:, :n], Z[:, n:2 * n]
    for j in range(8): g[:, j], b[:, j] = np.where(np.isnan(g[:, j]), b[:, j], g[:, j]), np.where(np.isnan(b[:, j]), g[:, j], b[:, j])
    for j in list(range(8)) + list(range(n, n + 8)) + [2 * n, X.shape[1] - 1]: Z[:, j] = logit(Z[:, j])
    return Z


def learn(X, Y, day):
    """Trains on (X, Y). Returns a function giving the chance of rain."""
    import lightgbm as lgb
    from sklearn.linear_model import LogisticRegression
    Z = plain(X); mu = np.nan_to_num(np.nanmean(Z, 0)); sd = np.nan_to_num(np.nanstd(Z, 0)) + 1e-9; prep = lambda V: np.where(np.isnan(V), 0, (V - mu) / sd)
    lr = LogisticRegression(C=0.05, max_iter=2000).fit(prep(Z), Y)
    P = dict(objective="binary", metric="binary_logloss", learning_rate=0.03, num_leaves=15, min_data_in_leaf=200, feature_fraction=0.6, bagging_fraction=0.7, bagging_freq=1, lambda_l2=20, verbosity=-1, seed=1, deterministic=True, force_row_wise=True)
    u = np.unique(day); hold = day >= u[int(len(u) * 0.85)]; a = lgb.Dataset(X[~hold], Y[~hold]); m = lgb.train(P, a, 1500, valid_sets=[lgb.Dataset(X[hold], Y[hold], reference=a)], callbacks=[lgb.early_stopping(75, verbose=False)])
    ms = [lgb.train({**P, "seed": k}, lgb.Dataset(X, Y), max(m.best_iteration, 1)) for k in (1, 2, 3)]
    return lambda V: sig((lr.decision_function(prep(plain(V))) + np.mean([k.predict(V, raw_score=True) for k in ms], 0)) / 2)


def odds(K, X, Y, months):
    """{(day, city): learner's chance of rain} for the test months, each trained only on earlier days."""
    d = np.array([k[0] for k in K]); p = {}
    for m in months:
        tr = (d < m + "-01") & ~np.isnan(Y); te = np.char.startswith(d, m)
        if not te.any(): continue
        X2 = climate(K, X, Y, tr); f = learn(X2[tr], Y[tr], d[tr])
        for i, v in zip(np.flatnonzero(te), f(X2[te])): p[K[i]] = float(v)
        print(f"  {m}: learned from {tr.sum():,} station-days, {te.sum():,} to predict", flush=True)
    return p


# ---------- scoring ----------
def fee(n, p): return math.ceil(0.07 * n * p * (1 - p) * 100 - 1e-9) / 100


def bet(r, worse=0.0):
    day, _, res, b, _ = r; p = round(1 - b + worse, 4)
    if p >= 1: return None
    n = int(10 / p + 1e-9); f = fee(n, p); win = res == "no"; return (day, n * win - n * p - f, n * p + f, win, p)


def t_day(day, v):
    v = np.asarray(v, float)
    if len(v) < 6: return 0.0
    m = v.mean(); by = defaultdict(float)
    for d, x in zip(day, v): by[d] += x - m
    return float(m * len(v) / (math.sqrt(sum(x * x for x in by.values())) + 1e-9))


def line(name, b):
    b = [x for x in b if x]
    if not b: return f"| {name} | 0 | | | | |", 0, 0, 0
    pnl = sum(x[1] for x in b); ret = pnl / sum(x[2] for x in b); t = t_day([x[0] for x in b], [x[1] for x in b])
    return f"| {name} | {len(b)} | {sum(x[3] for x in b)} | {100 * np.mean([x[4] for x in b]):.0f}c | {'-' if pnl < 0 else '+'}${abs(pnl):,.2f} ({100 * ret:+.1f}%) | {t:+.1f} |", pnl, ret, t


def report(rows, p, raw):
    """rows with odds -> (text, passed)."""
    R = [r for r in rows if (r[0], r[1]) in p and r[2] in ("yes", "no") and 0 <= r[3] < r[4] <= 1]; P = lambda r: p[(r[0], r[1])]
    ok = lambda r, gap: 0.70 - 1e-9 <= 1 - r[3] <= 0.98 + 1e-9 and r[4] - r[3] <= gap + 1e-9; edge = lambda r: r[3] - P(r) - 0.07 * r[3] * (1 - r[3])
    all5 = [r for r in R if ok(r, 0.05)]; picks = [r for r in all5 if edge(r) >= 0.03]; one = [r for r in R if ok(r, 0.01)]
    main = line("**learner's picks, 1c worse (the test)**", [bet(r, 0.01) for r in picks]); base = line("every such \"no rain\", 1c worse", [bet(r, 0.01) for r in all5])
    passed = len(picks) >= 100 and main[1] > 0 and main[3] >= 2 and main[2] > base[2]
    L = ["# Rain learner for the \"no rain\" bets: the one-time test", "", f"Run {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC. {len(R):,} markets, {min(r[0] for r in R)} to {max(r[0] for r in R)}. Fake money, $10 a bet, after fees.", "",
         f"**Verdict: {'PASS (earns a watch-only learner)' if passed else 'NOT PASSED, drop it'}.**", "", "| Bets | Number | Won | Average price | Profit | t by day |", "|---|---|---|---|---|---|", main[0], line("learner's picks, at the ask", [bet(r) for r in picks])[0], base[0],
         line("learner passed on these, 1c worse", [bet(r, 0.01) for r in all5 if edge(r) < 0.03])[0], "", "For information: the norain bot's own rule (1c gap), split by the learner, at the ask", "", "| Bets | Number | Won | Average price | Profit | t by day |", "|---|---|---|---|---|---|",
         line("all", [bet(r) for r in one])[0], line("learner sees no loss (edge 0+)", [bet(r) for r in one if edge(r) >= 0])[0], line("learner says overpriced", [bet(r) for r in one if edge(r) < 0])[0], "", "## Whose odds are better? (average miss, lower is better)", "",
         "| Markets | Number | Learner | Kalshi | Raw forecast | Learner ahead by | t by day |", "|---|---|---|---|---|---|---|"]
    for name, S in (("all", R), ("\"no rain\" 70-98c, gap 5c or less", all5)):
        y = np.array([r[2] == "yes" for r in S], float); a = (np.array([P(r) for r in S]) - y) ** 2; k = (np.array([(r[3] + r[4]) / 2 for r in S]) - y) ** 2; w = np.nanmean((np.array([raw.get((r[0], r[1]), np.nan) for r in S]) - y) ** 2)
        L.append(f"| {name} | {len(S)} | {a.mean():.4f} | {k.mean():.4f} | {w:.4f} | {100 * (k.mean() - a.mean()) / k.mean():+.1f}% | {t_day([r[0] for r in S], k - a):+.1f} |")
    L += ["", "| Learner's picks by month, 1c worse | Number | Won | Average price | Profit | t by day |", "|---|---|---|---|---|---|"] + [line(m, [bet(r, 0.01) for r in picks if r[0][:7] == m])[0] for m in sorted({r[0][:7] for r in R})]
    L += ["", "| Learner's chance of rain | Markets | Really rained | Kalshi's price |", "|---|---|---|---|"]
    for a, z in ((0, .05), (.05, .1), (.1, .2), (.2, .4), (.4, .7), (.7, .9), (.9, 1.01)):
        S = [r for r in R if a <= P(r) < z]
        if S: L.append(f"| {100 * a:.0f}-{min(100 * z, 100):.0f}% | {len(S)} | {100 * np.mean([r[2] == 'yes' for r in S]):.0f}% | {100 * np.mean([(r[3] + r[4]) / 2 for r in S]):.0f}c |")
    return "\n".join(L) + "\n", passed


def span(a, z): return [a + D1 * i for i in range((z - a).days + 1)]


def check():
    """Data only: do the forecasts and station reports arrive, and do the reports match Kalshi's results? Scores nothing."""
    rows, mid = quotes(); st = {c: v for c, v in stations().items() if c in mid}; codes = {s: mid[c] for c, (s, _, _) in st.items()}
    print(len(rows), "quotes; cities without a station:", sorted(set(mid) - set(st))); truth, bad = pull_truth(codes, [2026]); print("station reports that failed:", bad)
    n = same = trace = 0
    for d, c, res, _, _ in rows:
        v = truth.get((st[c][0], d)) if c in st else None; w = wet(v)
        if w is None: continue
        n += 1; same += w == (res == "yes")
        if v == "T": trace += res == "yes"
    print(f"Station reports match Kalshi on {same} of {n}; trace days that Kalshi called rain: {trace}")
    for d in (dt.date(2020, 3, 5), dt.date(2026, 12, 20)):
        r, b = pull_runs([d], codes)
        for m in MODELS:
            g = r.get((m, d), {}); full = [s for s, v in g.items() if not math.isnan(v[0])]; print(d, m, "stations with rain chances:", len(full), "of", len(codes), "| missing:", sorted(set(codes) - set(full))[:12])
            if m == "NBS" and len(full) < 0.8 * len(codes): raise SystemExit("CHECK FAILED: forecasts missing")
    if n < 3500 or same < 0.97 * n: raise SystemExit("CHECK FAILED: station reports do not match Kalshi")
    print("CHECK OK")


def score():
    path = os.path.join(OUT, "rain_learner.md")
    if os.path.exists(path): print("Already scored. This test runs once."); return
    rows, mid = quotes(); st = {c: v for c, v in stations().items() if c in mid}; codes = {s: mid[c] for c, (s, _, _) in st.items()}; days = span(FIRST, LAST)
    truth, bad = pull_truth(codes, range(FIRST.year, LAST.year + 1)); print("station-years that failed:", bad)
    runs, failed = pull_runs(days, codes)
    if failed > 10 or len(bad) > 5: raise SystemExit("Not scored: too many downloads failed")
    K, X, Y = table(runs, truth, st, mid, days); got = Counter(k[0][:4] for k in K); print("station-days by year:", dict(got), "| with a report:", int((~np.isnan(Y)).sum()))
    if (~np.isnan(Y)).sum() < 50000: raise SystemExit("Not scored: too little history arrived")
    with gzip.open(os.path.join(OUT, "rain_learner_days.csv.gz"), "wt", newline="") as fh:
        w = csv.writer(fh); w.writerow(["day", "city", "rained"] + [f"{m}_{n}" for m in MODELS for n in NAMES]); w.writerows([*k, y] + [round(v, 4) for v in x[:2 * len(NAMES)]] for k, y, x in zip(K, Y, X))
    p = odds(K, X, Y, sorted({r[0][:7] for r in rows})); raw = {k: x[2 * len(NAMES)] for k, x in zip(K, X)}
    with open(os.path.join(OUT, "rain_learner_odds.csv"), "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["day", "city", "result", "bid24", "ask24", "learner"]); w.writerows([*r, round(p[(r[0], r[1])], 4)] for r in rows if (r[0], r[1]) in p)
    text, _ = report(rows, p, raw); text += f"\nLearned from {int((~np.isnan(Y)).sum()):,} station-days since {FIRST}. {failed} forecast downloads failed.\n"
    open(path, "w").write(text); print(text)


if __name__ == "__main__": {"check": check, "score": score}[sys.argv[1]]()
