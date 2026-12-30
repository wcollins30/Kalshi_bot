"""15-minute Bitcoin PAPER bot: works out its own odds every second and paper-bets when Kalshi's price is far enough off.

PAPER ONLY: public prices, no Kalshi key, no code that can place an order.

The market (KXBTC15M): YES if the CF Benchmarks Bitcoin index, averaged over the last 60 seconds of the window, is at
or above its average over the 60 seconds before the window opened (the "strike").

The model, once a second:
  1. Bitcoin's move since the window opened, from Coinbase and Bitstamp. Each exchange is compared with its own average
     over the same 60 seconds the strike was measured on, so steady differences from the index cancel out.
  2. How much Bitcoin has been moving lately (10-second changes over the last 15 and 60 minutes), plus how well our two
     exchanges have tracked the real index (checked each time a new strike is published).
  3. Chance the final 60-second average ends at or above the strike. Inside the last minute, the part of the average
     that already happened is counted as known.
The bet: chance minus price minus fee is 5+ points, price 5-95c, gap 3c or less, 30 seconds to 14 minutes left, $10,
one bet per market. To be realistic it "sends" at the price it sees and only counts as filled if that price or better is
still there on the next look, about a second later. The first miss in each market is saved too.

Files in the data folder (branch btc15-data): btc15_trades.csv, btc15_summary.md, checks/DATE.csv (model vs market odds
at fixed times in every window, the real test of the model). raw/ holds every second and stays on the server.

Coins: Bitcoin by default. server/bots.txt starts the same bot for ETH and SOL, each with its own data folder, branch,
learner and score.

A second model that learns (learner.py) works out its own odds every second too, and they are
saved beside the formula's and Kalshi's. It never bets and never changes
the formula or the bets above; if it breaks, this bot carries on without it."""
import collections, concurrent.futures as cf, csv, datetime as dt, glob, gzip, http.client, io, json, math, os, socket
import subprocess, sys, threading, time, traceback
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo
import learner

COIN = os.environ.get("BOT_SETTING") or "BTC"
# digits kept, starting guess for index tracking error (0.01% units), how far the two exchanges' moves may differ
DIGITS, TRACK_BP, MAX_DISAGREE = {"BTC": (2, 0.6, 0.0005), "ETH": (3, 0.8, 0.0008), "SOL": (5, 1.5, 0.0015), "NEAR": (5, 3, 0.0025)}[COIN]
NAME = f"{COIN.lower()}15"
DATA = os.environ.get("BOT_DATA") or os.environ.get("BTC15_DATA", "/home/bot/btc15-data")
BRANCH = f"{NAME}-data"
KALSHI = os.environ.get("BTC15_KALSHI", "https://external-api.kalshi.com/trade-api/v2,https://api.elections.kalshi.com/trade-api/v2").split(",")
COINBASE = os.environ.get("BTC15_COINBASE", "https://api.exchange.coinbase.com")
BITSTAMP = os.environ.get("BTC15_BITSTAMP", "https://www.bitstamp.net")
SERIES = f"KX{COIN}15M"

STAKE, MIN_EDGE, LO, HI, MAX_GAP = 10, 0.05, 0.05, 0.95, 0.03
MIN_LEFT, MAX_LEFT = 30, 840
CHECK_AT = (720, 600, 480, 300, 180, 120, 60, 30)      # seconds left at which model and market odds are scored
WARMUP = 600                                            # seconds of prices needed before the model speaks
TRACK_PRIOR = 10                                        # the starting guess for tracking error is worth 10 observations
BACKUP_SECONDS, RAW_DAYS = 1800, 60
EPS = 1e-9
STUDY = learner.__file__                                # what runs the nightly study (near_bot.py has its own)
RULE = ("Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with "
        "t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.")
LEARNER_TITLE = "## The learner (watches only, never bets)"
LEARNER_RULE = ("Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if "
                "its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.")

FIELDS = ["opened", "ticker", "kind", "side", "price", "model_chance", "edge", "secs_left", "strike", "index_est", "sigma",
          "yes_bid", "yes_ask", "qty", "contracts", "fee", "cost", "status", "result", "pnl", "settled"]
CHECK_FIELDS = ["ticker", "open", "secs_left", "model", "yes_bid", "yes_ask", "learner", "lead", "ms5", "ms15", "ms60", "ms240", "ms1440",
                "m1", "m5", "m15", "result"]
RAW_FIELDS = ["time", "ticker", "secs_left", "coinbase", "bitstamp", "index_est", "model", "learner", "yes_bid", "yes_bid_qty", "yes_ask", "yes_ask_qty"]


def log(*a):
    print(*a, flush=True)


def iso(t):
    return dt.datetime.fromtimestamp(t, dt.timezone.utc).isoformat(timespec="seconds")


def stamp(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()


# ---------------------------------------------------------------- the model

def normal_cdf(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def chance_yes(strike, index_now, secs_left, sigma, track_sd, final_minute=()):
    """Chance the average of the last 60 seconds is at or above the strike.
    sigma: dollars per square-root second. final_minute: index values already seen inside the last minute."""
    if secs_left >= 60:
        mean, var = index_now, sigma ** 2 * (secs_left - 40)          # (T-60) seconds of drift, then a 60s average (60/3)
    else:
        left = max(secs_left, 0) / 60
        seen = sum(final_minute) / len(final_minute) if final_minute else index_now
        mean, var = seen * (1 - left) + index_now * left, sigma ** 2 * secs_left ** 3 / 10800
    p = 0
    for scale, weight in ((0.7, 0.25), (1, 0.5), (1.4, 0.25)):         # we never know the exact volatility: fatter tails
        p += weight * normal_cdf((mean - strike) / math.sqrt(max(var * scale ** 2 + track_sd ** 2, 1e-6)))
    return p


def sigma_from(prices, now):
    """Dollars per root-second from 10-second changes: half the last 15 minutes, half the last hour. None until warm."""
    if not prices or now - prices[0][0] < WARMUP: return None
    grid, nxt = [], None
    for t, p in prices:
        if nxt is None or t >= nxt: grid.append((t, p)); nxt = t + 10
    sq = [(t, (p - p0) ** 2 / (t - t0)) for (t0, p0), (t, p) in zip(grid, grid[1:]) if t - t0 < 20]
    out = []
    for span in (900, 3600):
        xs = [v for t, v in sq if t >= now - span]
        if len(xs) < 30: return None
        out.append(sum(xs) / len(xs))
    floor = prices[-1][1] * 0.10 / math.sqrt(365 * 86400)              # never below 10% a year
    return max(math.sqrt(sum(out) / 2), floor)


def average(prices, start, end, need):
    xs = [p for t, p in prices if start <= t < end]
    return sum(xs) / len(xs) if len(xs) >= need else None


def contracts_for(price):
    return max(int(STAKE / price + EPS), 1)


def taker_fee(c, price):
    return math.ceil(0.07 * c * price * (1 - price) * 100 - EPS) / 100


def best_bet(p, book, secs_left):
    """(side, price, chance, edge, qty) with the bigger edge if it clears the bar, else None."""
    if book is None or p is None or not MIN_LEFT <= secs_left <= MAX_LEFT: return None
    yb, ybq, ya, yaq = book
    if ya - yb > MAX_GAP + EPS: return None
    out = []
    for side, price, q, win in (("YES", ya, yaq, p), ("NO", round(1 - yb, 4), ybq, 1 - p)):
        if not LO - EPS <= price <= HI + EPS: continue
        c = contracts_for(price); edge = win - price - taker_fee(c, price) / c
        if edge >= MIN_EDGE and q >= c: out.append((side, price, win, edge, q))
    return max(out, key=lambda x: x[3]) if out else None


# ---------------------------------------------------------------- fast web requests (one kept-open connection each)

class Site:
    def __init__(self, base):
        u = urlsplit(base); self.u, self.prefix, self.conn = u, u.path, None

    def get(self, path, timeout=2.5):
        for attempt in (1, 2):
            fresh = self.conn is None
            try:
                if fresh:
                    kind = http.client.HTTPSConnection if self.u.scheme == "https" else http.client.HTTPConnection
                    self.conn = kind(self.u.netloc, timeout=timeout)
                self.conn.request("GET", self.prefix + path, headers={"User-Agent": "kalshi-paper-bot/btc15", "Accept": "application/json"})
                r = self.conn.getresponse(); body = r.read()
                if r.status != 200: raise BadReply(r.status)
                return json.loads(body)
            except BadReply: raise
            except (OSError, http.client.HTTPException, ValueError):
                self.close()
                if fresh or attempt == 2: raise                         # an old connection may just have timed out: retry once

    def close(self):
        try: self.conn and self.conn.close()
        finally: self.conn = None


class BadReply(Exception):
    pass


def mid(bid, ask):
    b, a = float(bid), float(ask)
    if not 0 < b <= a or a / b > 1.002: raise ValueError(f"odd quote {b}/{a}")
    return (a + b) / 2


def coinbase(site):
    d = site.get(f"/products/{COIN}-USD/book?level=1"); return mid(d["bids"][0][0], d["asks"][0][0])


def bitstamp(site):
    d = site.get(f"/api/v2/ticker/{COIN.lower()}usd/"); return mid(d["bid"], d["ask"])


def kalshi_book(site, ticker):
    """(best YES bid, contracts there, best YES ask, contracts there), or None if a side is empty."""
    d = site.get(f"/markets/{ticker}/orderbook?depth=3"); b = d.get("orderbook_fp") or d.get("orderbook") or {}
    def best(side):
        xs = [(float(l[0]), float(l[1])) for l in (b.get(f"{side}_dollars") or b.get(side) or [])]
        xs = [(p / 100 if p > 1 else p, q) for p, q in xs]
        return max(xs) if xs else None
    y, n = best("yes"), best("no")
    return (y[0], y[1], round(1 - n[0], 4), n[1]) if y and n else None


# ---------------------------------------------------------------- files

def write_safely(path, text):
    tmp = path + ".tmp"
    with open(tmp, "w", newline="") as fh: fh.write(text); fh.flush(); os.fsync(fh.fileno())
    os.replace(tmp, path)


class Files:
    def __init__(self):
        os.makedirs(os.path.join(DATA, "checks"), exist_ok=True); os.makedirs(os.path.join(DATA, "raw"), exist_ok=True)
        self.ledger = os.path.join(DATA, f"{NAME}_trades.csv"); self.rows = []
        if os.path.exists(self.ledger):
            with open(self.ledger, newline="") as fh:
                rd = csv.DictReader(fh); self.rows = list(rd)
                if rd.fieldnames != FIELDS or any(None in r or None in r.values() for r in self.rows):
                    raise SystemExit(f"{self.ledger} looks damaged. Stopping instead of overwriting it.")
        self.score = dict(n=0, model=0.0, market=0.0); self.lscore = dict(n=0, model=0.0, market=0.0, learner=0.0)
        for f in glob.glob(os.path.join(DATA, "checks", "*.csv")):
            with open(f, newline="") as fh:
                for r in csv.DictReader(fh):
                    try: self.add_score(float(r["model"]), float(r["yes_bid"]), float(r["yes_ask"]), r["result"], r["learner"])
                    except (TypeError, ValueError): pass
        self.save()

    def add_score(self, model, yb, ya, result, learned):
        y = float(result == "yes"); s = self.score
        s["n"] += 1; s["model"] += (model - y) ** 2; s["market"] += ((yb + ya) / 2 - y) ** 2
        if learned in ("", None): return
        s = self.lscore; s["n"] += 1; s["learner"] += (float(learned) - y) ** 2
        s["model"] += (model - y) ** 2; s["market"] += ((yb + ya) / 2 - y) ** 2

    def save(self):
        buf = io.StringIO(newline=""); w = csv.DictWriter(buf, fieldnames=FIELDS); w.writeheader(); w.writerows(self.rows)
        write_safely(self.ledger, buf.getvalue())

    def add_checks(self, day, checks, result):
        path = os.path.join(DATA, "checks", f"{day}.csv"); new = not os.path.exists(path)
        with open(path, "a", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=CHECK_FIELDS)
            if new: w.writeheader()
            for c in checks:
                w.writerow(dict(c, result=result)); self.add_score(c["model"], c["yes_bid"], c["yes_ask"], result, c["learner"])

    def add_raw(self, day, raw):
        path = os.path.join(DATA, "raw", f"{day}.csv.gz"); new = not os.path.exists(path)
        with gzip.open(path, "at", newline="") as fh:
            w = csv.writer(fh)
            if new: w.writerow(RAW_FIELDS)
            w.writerows(raw)
        for f in glob.glob(os.path.join(DATA, "raw", "*.csv.gz")):
            if time.time() - os.path.getmtime(f) > RAW_DAYS * 86400: os.remove(f)

    def summary(self, now):
        def line(kind):
            xs = [r for r in self.rows if r["kind"] == kind and r["status"] == "settled"]
            if not xs: return f"| {kind} | 0 | | | |"
            pnl, cost = sum(float(r["pnl"]) for r in xs), sum(float(r["cost"]) for r in xs)
            won = sum((r["result"] == "yes") == (r["side"] == "YES") for r in xs)
            return f"| {kind} | {len(xs)} | {won} ({won / len(xs):.0%}) | {sum(float(r['model_chance']) for r in xs) / len(xs):.0%} | ${pnl:,.2f} ({pnl / cost * 100:+.1f}%) |"
        s = self.score; n = max(s["n"], 1)
        L = [f"# 15-minute {COIN} model bot: PAPER results", "",
             f"Last good check {iso(now)[:16]} UTC. Fake money, live prices, $10 per bet, fees included.", "",
             "| | Settled | Won | Model expected | Profit |", "|---|---|---|---|---|", line("bet"), line("missed"), "",
             "\"missed\" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.", "",
             "## Is the model better than the market?", "",
             (f"Average miss over {s['n']} checks (lower is better): model {s['model'] / n:.4f}, Kalshi's price {s['market'] / n:.4f}."
              if s["n"] else "No finished windows scored yet."), "",
             RULE, "", LEARNER_TITLE, "",
             ("Average miss on the same {} checks: learner {:.4f}, formula {:.4f}, Kalshi's price {:.4f}.".format(
                 self.lscore["n"], *(self.lscore[k] / self.lscore["n"] for k in ("learner", "model", "market")))
              if self.lscore["n"] else "No learner checks scored yet."), "",
             LEARNER_RULE]
        write_safely(os.path.join(DATA, f"{NAME}_summary.md"), "\n".join(L) + "\n")


def git(*args):
    return subprocess.run(["git", "-C", DATA, *args], capture_output=True, text=True, timeout=90, env=dict(os.environ, GIT_TERMINAL_PROMPT="0"))


def backup_forever():
    """Runs beside the main loop so a slow upload never delays a price check. Never forces, never touches main."""
    time.sleep(20)
    while True:
        try:
            git("add", "--", f"{NAME}_trades.csv", f"{NAME}_summary.md", "checks",
                *(f for f in ("learner_report.md", "learner_history.csv", "learner_weights.json") if os.path.exists(os.path.join(DATA, f))))
            if git("diff", "--cached", "--quiet").returncode: git("commit", "-qm", f"{COIN} model paper results [skip ci]")
            r = git("push", "-q", "origin", f"HEAD:refs/heads/{BRANCH}")
            log("backed up to GitHub" if not r.returncode else "backup: push failed, will retry: " + r.stderr.strip()[-300:])
        except (OSError, subprocess.SubprocessError) as ex: log("backup failed, will retry:", ex)
        time.sleep(BACKUP_SECONDS)


def still_alive():
    addr = os.environ.get("NOTIFY_SOCKET")
    if not addr: return
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as s:
            s.settimeout(0.5); s.connect("\0" + addr[1:] if addr[0] == "@" else addr); s.sendall(b"WATCHDOG=1")
    except OSError: pass


# ---------------------------------------------------------------- the learner's side (runs beside the main loop)

def midnight(now, days=1):
    """The next midnight Central (days=1) or the last one (days=0)."""
    d = dt.datetime.fromtimestamp(now, ZoneInfo("America/Chicago")); return dt.datetime.combine(d.date() + dt.timedelta(days), dt.time(), d.tzinfo).timestamp()


class Learner:
    """Keeps a day of one-minute prices, refits once a day in a separate low-priority process, and gives its odds."""
    def __init__(self):
        self.minutes, self.weights, self.loaded, self.job, self.next_fit = {}, None, 0, None, time.time() + 60; self.last_err = 0

    def forever(self):
        while True:
            try: self.upkeep()
            except Exception as ex: log(f"learner problem, betting not affected: {type(ex).__name__} {ex}")
            time.sleep(20)

    def upkeep(self):
        now = time.time(); keep = dict(self.minutes)
        start = max(max(keep, default=0) - 120, now - 1500 * 60)
        while start < now:
            for c in learner.candles(COINBASE, COIN, start, min(start + 299 * 60, now)):
                if c[0] + 60 <= now: keep[int(c[0])] = float(c[4])
            start += 300 * 60
        self.minutes = {t: p for t, p in keep.items() if t > now - 1500 * 60}
        path = os.path.join(DATA, "learner_weights.json")
        if os.path.exists(path) and os.path.getmtime(path) != self.loaded:
            self.weights = json.load(open(path)); self.loaded = os.path.getmtime(path); log("learner: using new weights")
        if self.job and self.job.poll() is not None:
            if self.job.returncode: log("learner: refit failed, will retry in an hour"); self.next_fit = now + 3600
            self.job = None
        if self.job is None and now >= self.next_fit:
            tonight = midnight(now)                                    # studies at midnight Central, or right away if it missed one
            if self.loaded < midnight(now, 0): self.job = subprocess.Popen([sys.executable, "-B", STUDY, DATA, COINBASE, COIN], preexec_fn=lambda: os.nice(10))
            self.next_fit = tonight

    def think(self, secs_left, idx, strike, prices, now):
        """Learner columns for one check; blanks if anything is missing. Never raises."""
        try:
            mins = self.minutes; end = max(mins)
            if now - end > 240: return {}
            ps = [mins.get(end - 60 * i) for i in range(1441)]
            if sum(p is None for p in ps) > 5: return {}
            for i in range(1440, -1, -1):
                if ps[i] is None: ps[i] = ps[i + 1] if i < 1440 and ps[i + 1] else next(p for p in ps if p)
            sq = [math.log(a / b) ** 2 for a, b in zip(ps, ps[1:])]
            ms = [sum(sq[:n]) / n for n in (5, 15, 60, 240, 1440)]
            here = prices[-1][1]; back = []
            for n in (60, 300, 900):
                t, p = min(prices, key=lambda x: abs(x[0] - (now - n)))
                if abs(t - (now - n)) > 5: return {}
                back.append(math.log(here / p))
            lead = (idx - strike) / idx
            out = dict(lead=f"{lead:.8f}", **{k: f"{v:.4g}" for k, v in zip(("ms5", "ms15", "ms60", "ms240", "ms1440"), ms)},
                       **{k: f"{v:.8f}" for k, v in zip(("m1", "m5", "m15"), back)})
            if self.weights: out["learner"] = round(learner.odds(self.weights, secs_left, lead, ms, back, now)[0], 4)
            return out
        except Exception as ex:
            if now - self.last_err >= 60: self.last_err = now; log(f"learner check problem, betting not affected: {type(ex).__name__} {ex}")
            return {}


# ---------------------------------------------------------------- the bot

class Bot:
    def __init__(self):
        self.files = Files(); self.learner = Learner(); self.pool = cf.ThreadPoolExecutor(3)
        self.sites = {"coinbase": Site(COINBASE), "bitstamp": Site(BITSTAMP)}; self.kalshi_sites = [Site(b) for b in KALSHI]; self.ks = self.kalshi_sites[0]
        self.prices = {k: collections.deque(maxlen=4000) for k in self.sites}
        self.m = None; self.pending = None; self.quiet_until = 0; self.next_find = 0; self.next_settle = 0
        self.errors = collections.deque(maxlen=40); self.prev = None; self.waiting = {}; self.last_msg = self.last_err = 0

    # -- windows
    def find_market(self, now):
        """The window that is open right now, once Kalshi has published its strike."""
        for x in self.ks.get(f"/markets?series_ticker={SERIES}&status=open&limit=10").get("markets") or []:
            if x.get("floor_strike") and x.get("open_time") and stamp(x["open_time"]) <= now < stamp(x["close_time"]):
                o, strike = stamp(x["open_time"]), float(x["floor_strike"])
                base = {k: average(q, o - 60, o, 40) for k, q in self.prices.items()}
                self.learn_tracking(o, strike, base)
                self.prev = (stamp(x["close_time"]), strike, base)
                self.m = dict(ticker=x["ticker"], open=o, close=stamp(x["close_time"]), strike=strike, base=base,
                              last_min=[], raw=[], checks=[], left=None)
                self.pending = None
                return

    def learn_tracking(self, opened, strike, base):
        """The new strike is the last window's true final average, so it shows how far off our own estimate was."""
        if not self.prev or self.prev[0] != opened: return
        _, old_strike, old = self.prev
        moves = [base[k] - old[k] for k in base if base[k] is not None and old[k] is not None]
        if moves: self.errors.append(sum(moves) / len(moves) - (strike - old_strike))

    def tracking_sd(self, price):
        guess = price * TRACK_BP / 1e4
        return math.sqrt((TRACK_PRIOR * guess ** 2 + sum(e * e for e in self.errors)) / (TRACK_PRIOR + len(self.errors)))

    def end_window(self):
        m, self.m, self.pending = self.m, None, None
        self.files.add_raw(iso(m["open"])[:10], m["raw"]); self.waiting[m["ticker"]] = m

    # -- one second
    def model(self, now):
        """(index estimate, sigma, chance of YES); Nones when the inputs aren't good enough."""
        m = self.m; moves = []
        for k, q in self.prices.items():
            if q and now - q[-1][0] <= 3 and m["base"][k] is not None: moves.append(q[-1][1] - m["base"][k])
        if not moves: return None, None, None
        idx = m["strike"] + sum(moves) / len(moves)
        if now >= m["close"] - 60: m["last_min"].append(idx)
        if max(moves) - min(moves) > MAX_DISAGREE * idx: return idx, None, None
        left = m["close"] - now
        if left < 60 and len(m["last_min"]) < 0.8 * (60 - left) - 2: return idx, None, None   # missed part of the final minute
        sig = next((s for s in (sigma_from(q, now) for q in self.prices.values() if q and now - q[-1][0] <= 3) if s), None)
        if sig is None: return idx, None, None
        return idx, sig, chance_yes(m["strike"], idx, left, sig, self.tracking_sd(idx), m["last_min"])

    def record(self, kind, now, bet, price, book, idx, sig):
        side, _, win, _, _ = bet; c = contracts_for(price); fee = taker_fee(c, price)
        self.files.rows.append(dict(opened=iso(now), ticker=self.m["ticker"], kind=kind, side=side, price=price,
            model_chance=round(win, 4), edge=round(win - price - fee / c, 4), secs_left=round(self.m["close"] - now), strike=self.m["strike"],
            index_est=round(idx, DIGITS), sigma=round(sig, DIGITS + 2), yes_bid=book[0], yes_ask=book[2], qty=book[3] if side == "YES" else book[1],
            contracts=c, fee=fee, cost=round(c * price + fee, 2), status="open", result="", pnl="", settled=""))
        self.files.save()
        log(f"{'paper bet' if kind == 'bet' else 'missed'} {self.m['ticker']} {side} at {price * 100:.0f}c, model says {win:.0%}")

    def has(self, kind):
        return any(r["ticker"] == self.m["ticker"] and r["kind"] == kind for r in reversed(self.files.rows[-6:]))

    def tick(self):
        now = time.time()
        if self.m and now >= self.m["close"]: self.end_window()
        if self.m is None and now >= max(self.quiet_until, self.next_find):
            self.next_find = now + 2
            try: self.find_market(now)
            except BadReply as ex: self.kalshi_said_no(ex, now)
        jobs = {k: self.pool.submit(f, self.sites[k]) for k, f in (("coinbase", coinbase), ("bitstamp", bitstamp))}
        want_book = self.m and now >= self.quiet_until
        book_job = self.pool.submit(kalshi_book, self.ks, self.m["ticker"]) if want_book else None
        for k, j in jobs.items():
            try: self.prices[k].append((time.time(), j.result()))
            except Exception as ex: self.problem(k, ex)
        book = None
        if book_job:
            try: book = book_job.result()
            except BadReply as ex: self.kalshi_said_no(ex, now)
            except Exception as ex: self.other_address(); self.problem("kalshi", ex)
        now = time.time(); m = self.m
        if m and now < m["close"]: self.think(now, book)
        if now >= self.next_settle and now >= self.quiet_until: self.next_settle = now + 10; self.settle(now)
        if now - self.last_msg >= 900:
            self.last_msg = now; self.files.summary(now)
            log(f"check ok: {len(self.files.rows)} rows on file, {self.files.score['n']} model checks scored"
                + ("" if self.m else ", waiting for the next window"))

    def think(self, now, book):
        m = self.m; left = m["close"] - now; idx, sig, p = self.model(now)
        last = {k: q[-1][1] if q and now - q[-1][0] <= 3 else "" for k, q in self.prices.items()}
        r = lambda x, n: "" if x is None else round(x, n)
        # the learner was never trained inside the final minute, so it stays silent there
        seen = self.learner.think(left, idx, m["strike"], self.prices["coinbase"], now) if idx is not None and left >= 58 else {}
        m["raw"].append([round(now, 2), m["ticker"], round(left, 1), last["coinbase"], last["bitstamp"], r(idx, DIGITS), r(p, 4), seen.get("learner", ""), *(book or ["", "", "", ""])])
        self.show(now, left, idx, p, book, seen)
        before, m["left"] = m["left"], left
        if p is not None and book and before is not None:
            for mark in CHECK_AT:
                if before > mark >= left and before - left < 10:
                    row = dict.fromkeys(CHECK_FIELDS, "")
                    row.update(ticker=m["ticker"], open=int(m["open"]), secs_left=mark, model=round(p, 4), yes_bid=book[0], yes_ask=book[2])
                    if mark >= 60: row.update(seen)
                    m["checks"].append(row)
        if self.pending:                                    # last second's order "arrives" now
            bet, sent, old_idx, old_sig = self.pending
            if book is None: 
                if now - sent > 3: self.pending = None      # couldn't see the market, so we can't say what happened
                return
            self.pending = None
            side, limit = bet[0], bet[1]
            price, q = (book[2], book[3]) if side == "YES" else (round(1 - book[0], 4), book[1])
            if price <= limit + EPS and q >= contracts_for(price): self.record("bet", now, bet, price, book, old_idx, old_sig)
            elif not self.has("missed"): self.record("missed", now, bet, limit, book, old_idx, old_sig)
            return
        if self.has("bet"): return
        bet = self.choose(p, seen, book, left, before)
        if bet: self.pending = (bet, now, idx, sig)

    def choose(self, p, seen, book, left, before):
        """The formula's bet. near_bot.py replaces this."""
        return best_bet(p, book, left)

    def show(self, now, left, idx, p, book, seen):
        """Save what the live screen (watch.py) shows. Never raises."""
        try:
            m, w = self.m, self.learner.weights; s = dict(time=now, ticker=m["ticker"], left=left, strike=m["strike"], index=idx, model=p,
                learner=seen.get("learner"), yes_bid=book and book[0], yes_ask=book and book[2], has_weights=bool(w))
            if s["learner"] is not None:
                ms = [float(seen[k]) for k in ("ms5", "ms15", "ms60", "ms240", "ms1440")]
                s.update(likely=idx * learner.likely_move(w["move"], learner.vol_inputs(ms, now), left),
                         jumpy=math.sqrt(ms[1] / max(ms[4], 1e-12)), m5=float(seen["m5"]))
            path = os.path.join(DATA, "raw", "live.json")
            with open(path + ".tmp", "w") as fh: json.dump(s, fh)
            os.replace(path + ".tmp", path)
        except Exception as ex: self.problem("live screen (bot not affected)", ex)

    def settle(self, now):
        open_rows = {r["ticker"] for r in self.files.rows if r["status"] == "open"} - ({self.m["ticker"]} if self.m else set())
        todo = list(dict.fromkeys([*self.waiting, *open_rows]))
        for t in todo[:3]:
            try: x = self.ks.get(f"/markets/{t}").get("market") or {}
            except BadReply as ex: self.kalshi_said_no(ex, now); return
            if x.get("result") not in ("yes", "no"):
                if t in self.waiting: self.waiting[t] = self.waiting.pop(t)        # to the back of the line
                if now - (self.waiting.get(t) or {}).get("close", 0) > 300: self.next_settle = now + 60
                continue
            for r in self.files.rows:
                if r["ticker"] == t and r["status"] == "open":
                    won = (x["result"] == "yes") == (r["side"] == "YES"); c, price = int(r["contracts"]), float(r["price"])
                    r.update(status="settled", result=x["result"], settled=iso(now), pnl=round(c * ((1 - price) if won else -price) - float(r["fee"]), 2))
                    log(f"settled {t} {r['kind']} {'WON' if won else 'LOST'} ${r['pnl']}")
            self.files.save()
            w = self.waiting.pop(t, None)
            if w: self.files.add_checks(iso(w["open"])[:10], w["checks"], x["result"])
            self.files.summary(now)

    # -- trouble
    def kalshi_said_no(self, ex, now):
        self.quiet_until = now + 10; self.problem("kalshi (pausing 10 seconds)", ex)

    def other_address(self):
        """Kalshi has two addresses for the same data; if one can't be reached, use the other."""
        i = self.kalshi_sites.index(self.ks); self.ks = self.kalshi_sites[(i + 1) % len(self.kalshi_sites)]

    def problem(self, who, ex):
        if time.time() - self.last_err >= 60: self.last_err = time.time(); log(f"{who} problem, carrying on: {type(ex).__name__} {ex}")

    def run(self):
        rows = self.files.rows
        log(f"{COIN} model bot started: {sum(r['kind'] == 'bet' for r in rows)} bets on file, "
            f"{sum(r['status'] == 'open' for r in rows)} open. PAPER ONLY. Watching prices for {WARMUP // 60} minutes before any bet.")
        self.last_msg = time.time() - 890; pinged = 0
        while True:
            start = time.time()
            try: self.tick()
            except (OSError, http.client.HTTPException) as ex: self.other_address(); self.problem("kalshi connection", ex)
            except Exception: self.problem("check", RuntimeError(traceback.format_exc()[-900:]))
            if start - pinged > 30: still_alive(); pinged = start
            time.sleep(max(0.05, 1 - (time.time() - start)))


if __name__ == "__main__":
    bot = Bot()
    if "1" in (os.environ.get("BTC15_BACKUP"), os.environ.get("BOT_BACKUP")): threading.Thread(target=backup_forever, daemon=True).start()
    threading.Thread(target=bot.learner.forever, daemon=True).start()
    bot.run()
