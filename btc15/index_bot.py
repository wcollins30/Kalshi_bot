"""Version 2 coin bot (PAPER ONLY): the official index, live order books, and three rules. Runs beside the first three coin bots.

What is new
  Official index   Kalshi's own stream of the CF Benchmarks index that BTC, ETH and SOL 15-minute markets settle on, up to 5 times
                   a second, with the exact running average of the final minute. The first bots copy it from two exchanges.
  Live book        Every change in Kalshi's order book as it happens, instead of asking once a second.
Needs a READ-ONLY Kalshi key (index_key.py stores it on this server only). The bot checks the key can't trade and refuses it
otherwise. There is no code here that can place an order.

Three rules, each with its own $10 pretend bets, at most one per market. Fixed before the first bet (Dec 29, 2026):
  catchup   Kalshi's price 10 seconds ago, moved by what the index has done since. Bet when today's price is 3+ points behind that
            after fees; 60 seconds to 14 minutes left, gap 2c or less then and now. It trusts Kalshi's level and only uses news.
  level     The first bots' rule (our own odds 5+ points off the price, 30 seconds to 14 minutes left, gap 3c or less) on the
            official index. Shows whether better prices alone fix them.
  lastmin   5 to 55 seconds left, when part of the final average is already locked in: 3+ points after fees, gap 3c or less.
Prices 5-95c. A bet is "sent" at the price seen and only counts if that price or better is still there half a second later.
Each bet is also graded on where Kalshi's own price is 15 seconds later ("gain"): that settles far faster than wins and losses,
because one coin flip no longer decides a bet. Fifteen seconds is too long for lastmin, which is judged on profit only.
Verdict, once per rule, coins together, at 1,000 settled bets, counting each 15-minute window once because the coins move together:
catchup and level need a profit after fees AND an average gain after fees above zero with t >= 2.5; lastmin needs a profit with
t >= 2.5. Otherwise the rule is dropped. No tuning before that.

Without a key it still runs timing.py every 6 hours: who moves first, Kalshi or the coin, from the first bots' saved seconds."""
import base64, collections, concurrent.futures as cf, csv, glob, gzip, io, json, math, os, select, socket, ssl, struct, subprocess, sys
import tempfile, threading, time, traceback
from urllib.parse import urlsplit
import btc15_bot as B

COINS = {"BTC": "BRTI", "ETH": "ETHUSD_RTI", "SOL": "SOLUSD_RTI"}; BY_INDEX = {v: k for k, v in COINS.items()}
DATA = os.environ.get("BOT_DATA", "/home/bot/index15-data"); BRANCH = os.environ.get("BOT_BRANCH", "index15-data")
KEYS = os.environ.get("KALSHI_KEY_DIR", "/home/bot/.kalshi")
WS_URL = os.environ.get("INDEX_WS", "wss://external-api-ws.kalshi.com/trade-api/ws/v2"); REST = os.environ.get("INDEX_REST", B.KALSHI[0])
ANCHOR, SEND_DELAY, LATER = 10, 0.5, 15
RULES = {"catchup": dict(edge=0.03, gap=0.02, lo=60, hi=840), "level": dict(edge=0.05, gap=0.03, lo=30, hi=840), "lastmin": dict(edge=0.03, gap=0.03, lo=5, hi=55)}
CHECK_AT = (720, 600, 480, 300, 180, 120, 60, 30, 15)
FIELDS = ["opened", "coin", "ticker", "rule", "kind", "side", "price", "chance", "edge", "secs_left", "strike", "index", "final_avg", "seen_price", "qty",
          "contracts", "fee", "cost", "later", "status", "result", "pnl", "settled"]
CHECK_FIELDS = ["coin", "ticker", "open", "secs_left", "level", "catchup", "yes_bid", "yes_ask", "result"]
RAW_DAYS, TIMING_EVERY = 14, 6 * 3600
EPS = 1e-9
log = B.log


# ---------------------------------------------------------------- the key (read-only) and signing

def key_id():
    try: return open(os.path.join(KEYS, "key_id")).read().strip()
    except OSError: return ""


def sign(method, path, folder=KEYS, kid=None):
    """Headers Kalshi wants. Uses the server's own openssl, so nothing has to be installed."""
    pem = os.path.join(folder, "private.pem"); ts = str(int(time.time() * 1000)); text = (ts + method + path).encode()
    kind = subprocess.run(["openssl", "pkey", "-in", pem, "-noout", "-text"], capture_output=True, timeout=20)
    if kind.returncode: raise RuntimeError("the saved private key can't be read")
    if b"ED25519" in kind.stdout[:60].upper():
        with tempfile.NamedTemporaryFile() as fh:
            fh.write(text); fh.flush(); r = subprocess.run(["openssl", "pkeyutl", "-sign", "-rawin", "-inkey", pem, "-in", fh.name], capture_output=True, timeout=20)
    else: r = subprocess.run(["openssl", "dgst", "-sha256", "-sigopt", "rsa_padding_mode:pss", "-sigopt", "rsa_pss_saltlen:32", "-sign", pem], input=text, capture_output=True, timeout=20)
    if r.returncode: raise RuntimeError("signing failed")
    return {"KALSHI-ACCESS-KEY": kid or key_id(), "KALSHI-ACCESS-TIMESTAMP": ts, "KALSHI-ACCESS-SIGNATURE": base64.b64encode(r.stdout).decode()}


def can_only_read(folder=KEYS, kid=None):
    """True only if Kalshi itself says this key has read permission and nothing else."""
    import http.client
    kid = kid or key_id(); u = urlsplit(REST); path = u.path + "/api_keys"
    c = (http.client.HTTPSConnection if u.scheme == "https" else http.client.HTTPConnection)(u.netloc, timeout=15)
    try:
        c.request("GET", path, headers={**sign("GET", path, folder, kid), "User-Agent": "kalshi-paper-bot/index15"}); r = c.getresponse(); body = r.read()
        if r.status != 200: raise RuntimeError(f"Kalshi answered {r.status}")
    finally: c.close()
    mine = [k for k in json.loads(body).get("api_keys") or [] if k.get("api_key_id") == kid]
    if not mine: raise RuntimeError("Kalshi did not list this key")
    scopes = mine[0].get("scopes") or []; return bool(scopes) and all(s.split("::")[0] == "read" for s in scopes)


# ---------------------------------------------------------------- a small websocket client (standard library only)

class Socket:
    def __init__(self, url, headers):
        u = urlsplit(url); s = socket.create_connection((u.hostname, u.port or (443 if u.scheme == "wss" else 80)), timeout=15)
        if u.scheme == "wss": s = ssl.create_default_context().wrap_socket(s, server_hostname=u.hostname)
        self.s, self.buf, self.parts, self.heard = s, bytearray(), [], time.time(); nonce = base64.b64encode(os.urandom(16)).decode()
        s.sendall((f"GET {u.path} HTTP/1.1\r\nHost: {u.netloc}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: {nonce}\r\n"
                   "Sec-WebSocket-Version: 13\r\nUser-Agent: kalshi-paper-bot/index15\r\n" + "".join(f"{k}: {v}\r\n" for k, v in headers.items()) + "\r\n").encode())
        while b"\r\n\r\n" not in self.buf:
            d = s.recv(4096)
            if not d: raise ConnectionError("closed during hello")
            self.buf += d
        head, _, rest = bytes(self.buf).partition(b"\r\n\r\n"); status = head.split(b"\r\n")[0].decode("latin1").split(" ")[1]
        if status != "101": self.close(); raise ConnectionError(f"Kalshi answered {status}")
        self.buf = bytearray(rest)

    def frame(self, op, data):
        mask = os.urandom(4); n = len(data)
        head = bytes([0x80 | op]) + (bytes([0x80 | n]) if n < 126 else bytes([0xFE]) + struct.pack(">H", n) if n < 65536 else bytes([0xFF]) + struct.pack(">Q", n))
        self.s.sendall(head + mask + bytes(b ^ mask[i & 3] for i, b in enumerate(data)))

    def send(self, obj): self.frame(1, json.dumps(obj).encode())

    def poll(self, wait):
        """Every message that has arrived, waiting up to `wait` seconds for the first."""
        out = self.take()
        if out: return out
        if not (isinstance(self.s, ssl.SSLSocket) and self.s.pending()) and not select.select([self.s], [], [], wait)[0]:
            if time.time() - self.heard > 30: raise ConnectionError("nothing heard for 30 seconds")
            return []
        d = self.s.recv(262144)
        if not d: raise ConnectionError("closed")
        self.buf += d; self.heard = time.time(); return self.take()

    def take(self):
        out, b, at = [], self.buf, 0
        while len(b) - at >= 2:
            op, n, i = b[at] & 15, b[at + 1] & 127, at + 2; fin = b[at] & 128
            if n == 126:
                if len(b) < i + 2: break
                n, i = struct.unpack(">H", b[i:i + 2])[0], i + 2
            elif n == 127:
                if len(b) < i + 8: break
                n, i = struct.unpack(">Q", b[i:i + 8])[0], i + 8
            if n > 1 << 24: raise ConnectionError("message too big")
            if len(b) < i + n: break
            data = bytes(b[i:i + n]); at = i + n
            if op == 8: raise ConnectionError("closed by Kalshi")
            if op == 9: self.frame(10, data)
            elif op in (0, 1, 2):
                self.parts.append(data)
                if fin: out.append(json.loads(b"".join(self.parts))); self.parts = []
        del b[:at]; return out

    def close(self):
        try: self.s.close()
        except OSError: pass


# ---------------------------------------------------------------- the odds

def logit(p): p = min(max(p, 0.005), 0.995); return math.log(p / (1 - p))
def sigmoid(x): return 1 / (1 + math.exp(-x))


def chance(strike, index, left, sigma, avg=None, n=0):
    """Chance the final 60-second average ends at or above the strike. avg, n: the part of the final minute already counted."""
    if left >= 60 or not n: mean, var = index, sigma ** 2 * (max(left, 60) - 40)
    else: mean, var = (avg * n + index * (60 - n)) / 60, sigma ** 2 * (60 - n) ** 3 / 10800
    floor = (index * 2e-7) ** 2                                                   # rounding
    return sum(w * B.normal_cdf((mean - strike) / math.sqrt(var * k * k + floor)) for k, w in ((0.7, 0.25), (1, 0.5), (1.4, 0.25)))


def pick(rule, p, book, left):
    """(side, price, chance, edge, qty) if this rule wants a bet now."""
    r = RULES[rule]
    if p is None or book is None or not r["lo"] <= left <= r["hi"] or book[2] - book[0] > r["gap"] + EPS: return None
    out = []
    for side, price, q, win in (("YES", book[2], book[3], p), ("NO", round(1 - book[0], 4), book[1], 1 - p)):
        if not B.LO - EPS <= price <= B.HI + EPS: continue
        c = B.contracts_for(price); edge = win - price - B.taker_fee(c, price) / c
        if edge >= r["edge"] - EPS and q >= c: out.append((side, price, win, edge, q))
    return max(out, key=lambda x: x[3]) if out else None


class Coin:
    def __init__(self, name):
        self.name = name; self.prices = collections.deque(maxlen=3900); self.index = self.at = self.source = None; self.final = (None, 0, 0)
        self.sigma, self.sigma_at = None, 0; self.m = None; self.next_find = 0; self.finding = None; self.boundary = {}; self.fresh()

    def fresh(self):
        """Forget anything that depended on an unbroken connection."""
        self.yes, self.no, self.ready, self.top = {}, {}, False, None
        self.past = collections.deque(); self.pending = {}

    def book(self):
        """(best YES bid, contracts there, best YES ask, contracts there), or None."""
        if not self.ready or not self.yes or not self.no: return None
        y, n = max(self.yes), max(self.no); a = round(1 - n, 4)
        return (y, self.yes[y], a, self.no[n]) if a > y else None


# ---------------------------------------------------------------- files

def t_of(v):
    if len(v) < 6: return 0.0
    m = sum(v) / len(v); sd = math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1)); return m / (sd / math.sqrt(len(v))) if sd else 0.0


class Files:
    def __init__(self):
        for d in ("checks", "raw"): os.makedirs(os.path.join(DATA, d), exist_ok=True)
        self.ledger = os.path.join(DATA, "index15_trades.csv"); self.rows = []; self.lines = []
        if os.path.exists(self.ledger):
            with open(self.ledger, newline="") as fh:
                rd = csv.DictReader(fh); self.rows = list(rd)
                if rd.fieldnames != FIELDS or any(None in r or None in r.values() for r in self.rows): raise SystemExit(f"{self.ledger} looks damaged. Stopping instead of overwriting it.")
        self.score = {}; self.strikes = [0, 0.0]
        for f in glob.glob(os.path.join(DATA, "checks", "*.csv")):
            with open(f, newline="") as fh:
                for r in csv.DictReader(fh): self.add_score(r)

    def add_score(self, r):
        """catchup needs an anchor, so both are graded against Kalshi only where both exist, a minute or more before the end."""
        try: level, fast, k, y = float(r["level"]), float(r["catchup"]), (float(r["yes_bid"]) + float(r["yes_ask"])) / 2, float(r["result"] == "yes")
        except (TypeError, ValueError): return
        s = self.score.setdefault(r["coin"], [0, 0.0, 0.0, 0.0]); s[0] += 1
        for i, p in enumerate((level, fast, k)): s[i + 1] += (p - y) ** 2

    def save(self):
        buf = io.StringIO(newline=""); w = csv.DictWriter(buf, fieldnames=FIELDS); w.writeheader(); w.writerows(self.rows); B.write_safely(self.ledger, buf.getvalue())

    def add_checks(self, checks, result, opened):
        path = os.path.join(DATA, "checks", B.iso(opened)[:10] + ".csv"); new = not os.path.exists(path)
        with open(path, "a", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=CHECK_FIELDS)
            if new: w.writeheader()
            for c in checks: c = dict(c, result=result); w.writerow(c); self.add_score(c)

    def flush(self):
        """Every index tick and every change at the top of the book: time, coin, i or b, value or bid, blank or ask, seconds left, odds."""
        if not self.lines: return
        with gzip.open(os.path.join(DATA, "raw", "events-" + B.iso(time.time())[:10] + ".csv.gz"), "at") as fh: fh.write("\n".join(self.lines) + "\n")
        self.lines = []
        for f in glob.glob(os.path.join(DATA, "raw", "*.csv.gz")):
            if time.time() - os.path.getmtime(f) > RAW_DAYS * 86400: os.remove(f)

    def result(self, rule, coin=None, kind="bet"):
        xs = [r for r in self.rows if r["rule"] == rule and r["kind"] == kind and r["status"] == "settled" and coin in (None, r["coin"])]
        by = collections.defaultdict(float)
        for r in xs: by[r["ticker"].split("-")[1]] += float(r["pnl"])                 # one number per 15-minute window
        pnl, cost = sum(by.values()), sum(float(r["cost"]) for r in xs); gain = collections.defaultdict(list)
        for r in xs:
            if r["later"] not in ("", None): gain[r["ticker"].split("-")[1]].append(100 * (float(r["later"]) - float(r["price"]) - float(r["fee"]) / int(r["contracts"])))
        g = [sum(v) / len(v) for v in gain.values()]
        return dict(n=len(xs), won=sum(float(r["pnl"]) > 0 for r in xs), pnl=pnl, cost=cost, t=t_of(list(by.values())), gain=sum(g) / len(g) if g else None, gain_t=t_of(g))

    def summary(self, note):
        cash = lambda x: f"{'-' if x < 0 else ''}${abs(x):,.2f}"
        L = ["# Version 2 coin bot (official index + live books): PAPER results", "", f"Written {B.iso(time.time())[:16]} UTC. {note} Fake money, live prices, $10 a bet, fees included.", "",
             "| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |", "|---|---|---|---|---|---|---|---|"]
        for rule in RULES:
            for c in (*COINS, None):
                r = self.result(rule, c); L.append(f"| {rule} | {c or '**all**'} | {r['n']} | {r['won']} | {cash(r['pnl'])}" + (f" ({100 * r['pnl'] / r['cost']:+.1f}%)" if r["cost"] else "") + f" | {format(r['t'], '+.1f') if c is None and r['n'] else ''} | {'' if r['gain'] is None else format(r['gain'], '+.1f') + 'c'} | {format(r['gain_t'], '+.1f') if c is None and r['gain'] is not None else ''} |")
        L += ["", "Prices gone half a second later (do not count): " + ", ".join(f"{k} {self.result(k, None, 'missed')['n']}" for k in RULES) + ".", "", "## Odds compared with Kalshi's price (average miss, lower is better)", ""]
        L += [f"- {c}: {s[0]} checks. Our level {s[1] / s[0]:.4f}, catch-up {s[2] / s[0]:.4f}, Kalshi {s[3] / s[0]:.4f}." for c, s in sorted(self.score.items())] or ["- None yet."]
        if self.strikes[0]: L += ["", f"Index check: our copy of the target differed from Kalshi's by {self.strikes[1] / self.strikes[0] * 1e4:.4f} hundredths of a percent on average over {self.strikes[0]} windows since the last restart."]
        L += ["", "Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that."]
        B.write_safely(os.path.join(DATA, "index15_summary.md"), "\n".join(L) + "\n")


def backup_forever():
    time.sleep(240)
    while True:
        try:
            B.git("add", "--", *(f for f in ("index15_trades.csv", "index15_summary.md", "timing.md", "checks") if os.path.exists(os.path.join(DATA, f))))
            if B.git("diff", "--cached", "--quiet").returncode: B.git("commit", "-qm", "Version 2 coin bot paper results [skip ci]")
            r = B.git("push", "-q", "origin", f"HEAD:refs/heads/{BRANCH}"); log("backed up to GitHub" if not r.returncode else "backup: push failed, will retry")
        except (OSError, subprocess.SubprocessError) as ex: log("backup failed, will retry:", type(ex).__name__)
        time.sleep(1800)


# ---------------------------------------------------------------- the bot

class Bot:
    def __init__(self):
        self.files = Files(); self.coins = {c: Coin(c) for c in COINS}; self.ws = None; self.site = B.Site(REST); self.pool = cf.ThreadPoolExecutor(1)
        self.asked = {}; self.ids = 0; self.no_books(); self.waiting = {}; self.settling = None; self.next_settle = 0; self.next_flush = 0; self.last_msg = 0; self.last_err = 0; self.timing = None; self.next_timing = time.time() + 90

    # -- the stream
    def tell(self, cmd, about=None, **params): self.ids += 1; self.asked[self.ids] = about; self.ws.send(dict(id=self.ids, cmd=cmd, params=params))

    def no_books(self): self.sid = self.seq = None; self.queue, self.old = [], []

    def connect(self):
        self.ws = Socket(WS_URL, sign("GET", urlsplit(WS_URL).path)); self.asked = {}; self.no_books()
        for c in self.coins.values(): c.fresh()
        self.tell("subscribe", "1hz", channels=["cfbenchmarks_value"], index_ids=list(BY_INDEX)); self.tell("subscribe", "5hz", channels=["cfbenchmarks_value_5hz"], index_ids=list(BY_INDEX))
        for c in self.coins.values():
            if c.m: self.watch(c)
        log("connected to Kalshi's live feed")

    def watch(self, c):
        """All order books share one subscription, because Kalshi numbers their messages with one shared count."""
        t = c.m["ticker"]
        if self.sid is not None:
            self.tell("update_subscription", "books", sids=[self.sid], market_tickers=[t], action="add_markets")
            gone = [x for x in self.old if x != t]; self.old = []
            if gone: self.tell("update_subscription", "books", sids=[self.sid], market_tickers=gone, action="delete_markets")
        elif "books" in self.asked.values(): self.queue.append(c)
        else: self.tell("subscribe", "books", channels=["orderbook_delta"], market_tickers=[t])

    def hear(self, x):
        kind, m, now = x.get("type"), x.get("msg") or {}, time.time()
        if self.sid is not None and x.get("sid") == self.sid and x.get("seq") is not None:      # books and their confirmations, one count
            if self.seq is not None and x["seq"] != self.seq + 1 and not (x["seq"] == self.seq and not kind.startswith("orderbook")): raise ConnectionError(f"missed an order book message: expected {self.seq + 1}, got {x['seq']} ({kind})")
            self.seq = x["seq"]
        if kind == "cfbenchmarks_value_5hz": self.on_index(m, float(m["value_usd"]), int(m["source_ts_ms"]), now)
        elif kind == "cfbenchmarks_value":
            c = self.coins.get(BY_INDEX.get(m.get("index_id")))
            if not c: return
            d = json.loads(m["data"]); value, src = float(d["value"]), int(d["time"]); c.prices.append((src / 1000, value)); f = m.get("last_60s_windowed_average_15min")
            if f:
                c.final = (float(f["value"]), int(f["window_size"]), src / 1000)
                if int(f["window_size"]) >= 60: c.boundary[round(src / 1000 / 900) * 900] = float(f["value"])
            self.on_index(m, value, src, now)
        elif kind in ("orderbook_snapshot", "orderbook_delta"):
            c = next((c for c in self.coins.values() if c.m and c.m["ticker"] == m.get("market_ticker")), None)
            if not c: return
            if kind == "orderbook_snapshot":
                c.yes, c.no = ({round(float(p), 4): float(q) for p, q in m.get(k) or []} for k in ("yes_dollars_fp", "no_dollars_fp")); c.ready = True
            else:
                if not c.ready: return
                side = c.yes if m["side"] == "yes" else c.no; p = round(float(m["price_dollars"]), 4); q = side.get(p, 0) + float(m["delta_fp"])
                if q > 0.001: side[p] = q
                else: side.pop(p, None)
            b = c.book()
            if b != c.top:
                if b and (c.top is None or (b[0], b[2]) != (c.top[0], c.top[2])): self.files.lines.append(f"{now:.3f},{c.name},b,{b[0]},{b[2]},{c.m['close'] - now:.1f},")
                c.top = b; self.decide(c, now)
        elif kind == "subscribed":
            about = self.asked.get(x.get("id"))
            if about == "books":
                self.sid = m.get("sid"); todo, self.queue = self.queue, []
                for c in todo:
                    if c.m: self.watch(c)
        elif kind == "error" and self.asked.get(x.get("id")) == "books": raise ConnectionError(f"order books refused: code {m.get('code')} {str(m.get('msg'))[:80]}")
        elif kind == "error": self.problem("feed", RuntimeError(f"code {m.get('code')} {str(m.get('msg'))[:80]} (asked for {self.asked.get(x.get('id'))})"))

    def on_index(self, m, value, src, now):
        c = self.coins.get(BY_INDEX.get(m.get("index_id")))
        if not c or (c.source and src < c.source): return
        c.index, c.source, c.at = value, src, now; self.decide(c, now, tick=True)

    # -- thinking
    def odds(self, c, now):
        """(our level, catch-up) chance of YES; None where the inputs aren't good enough."""
        m = c.m
        if not m or c.index is None or now - c.at > 3: return None, None
        if now - c.sigma_at >= 5: c.sigma_at = now; c.sigma = B.sigma_from(c.prices, now)
        left = m["close"] - now; avg, n, at = c.final
        if c.sigma is None or left <= 0: return None, None
        if left < 58 and (now - at > 3 or n < 60 - left - 3): return None, None        # inside the final minute we need the real average
        p = chance(m["strike"], c.index, left, c.sigma, avg, n if left < 60 and now - at < 3 else 0)
        while c.past and now - c.past[0][0] > ANCHOR + 1: c.past.popleft()
        then = c.past[0] if c.past and ANCHOR - 1 <= now - c.past[0][0] else None
        fast = sigmoid(logit(then[1]) + logit(p) - logit(then[2])) if then and left >= 60 else None
        return p, fast

    def decide(self, c, now, tick=False):
        m = c.m
        if not m or not m["open"] <= now < m["close"]: return
        b = c.book(); self.fill(c, now, b)
        if m["later"] and now >= m["later"][0][0]:
            due, row = m["later"].pop(0)
            if b and now - due < 5: v = (b[0] + b[2]) / 2; row["later"] = round(v if row["side"] == "YES" else 1 - v, 4); self.files.save()
        left = m["close"] - now; p, fast = self.odds(c, now)
        if tick: self.files.lines.append(f"{now:.3f},{c.name},i,{c.index},{'' if p is None else round(p, 4)},{left:.1f},{'' if fast is None else round(fast, 4)}")
        if p is not None and b and b[2] - b[0] <= RULES["catchup"]["gap"] + EPS and (not c.past or now - c.past[-1][0] >= 0.2): c.past.append((now, (b[0] + b[2]) / 2, p))
        before, m["left"] = m.get("left"), left
        if before is not None and p is not None and b:
            for mark in CHECK_AT:
                if before > mark >= left and before - left < 5:
                    m["checks"].append(dict(coin=c.name, ticker=m["ticker"], open=int(m["open"]), secs_left=mark, level=round(p, 4), catchup="" if fast is None else round(fast, 4), yes_bid=b[0], yes_ask=b[2]))
        for rule, q in (("catchup", fast), ("level", p), ("lastmin", p)):
            if rule in c.pending or rule in m["done"]: continue
            bet = pick(rule, q, b, left)
            if bet: c.pending[rule] = (now, bet, dict(strike=m["strike"], index=c.index, final_avg=c.final[0] if left < 60 else ""))

    def fill(self, c, now, b):
        """Bets "sent" half a second ago arrive now, at whatever the book shows now."""
        for rule in [r for r, (t, *_) in c.pending.items() if now - t >= SEND_DELAY]:
            sent, bet, facts = c.pending.pop(rule)
            if b is None or now - sent > 3: continue                                 # couldn't see the market, so we can't say
            side, limit, win, _, _ = bet; price, q = (b[2], b[3]) if side == "YES" else (round(1 - b[0], 4), b[1])
            if price <= limit + EPS and q >= B.contracts_for(price): self.record("bet", c, rule, side, price, win, now, q, limit, facts); c.m["done"].add(rule)
            elif rule not in c.m["missed"]: self.record("missed", c, rule, side, limit, win, now, q, limit, facts); c.m["missed"].add(rule)

    def record(self, kind, c, rule, side, price, win, now, q, seen, facts):
        k = B.contracts_for(price); fee = B.taker_fee(k, price)
        self.files.rows.append(dict(opened=B.iso(now), coin=c.name, ticker=c.m["ticker"], rule=rule, kind=kind, side=side, price=price, chance=round(win, 4), edge=round(win - price - fee / k, 4),
            secs_left=round(c.m["close"] - now), seen_price=seen, qty=q, contracts=k, fee=fee, cost=round(k * price + fee, 2), later="", status="open", result="", pnl="", settled="", **facts))
        self.files.save()
        if kind == "bet" and rule != "lastmin": c.m["later"].append((now + LATER, self.files.rows[-1]))
        if kind == "bet": log(f"paper bet {rule} {c.m['ticker']} {side} at {price * 100:.0f}c, chance {win:.0%}")

    # -- windows and results (web requests run beside the stream so they never delay it)
    def find(self, coin):
        for x in self.site.get(f"/markets?series_ticker=KX{coin}15M&status=open&limit=10").get("markets") or []:
            if x.get("floor_strike") and x.get("open_time") and B.stamp(x["open_time"]) <= time.time() < B.stamp(x["close_time"]):
                return dict(ticker=x["ticker"], open=B.stamp(x["open_time"]), close=B.stamp(x["close_time"]), strike=float(x["floor_strike"]), checks=[], later=[], done=set(), missed=set())

    def windows(self, now):
        for c in self.coins.values():
            if c.m and now >= c.m["close"]:
                self.waiting[c.m["ticker"]] = c.m
                self.old.append(c.m["ticker"])
                c.m = None; c.fresh()
            if c.finding and c.finding.done():
                job, c.finding = c.finding, None
                try: c.m = job.result()
                except Exception as ex: c.next_find = now + 10; self.problem("finding the market", ex)
                if c.m:
                    for r in self.files.rows[-60:]:                                  # after a restart, don't bet the same market twice
                        if r["ticker"] == c.m["ticker"]: c.m["done" if r["kind"] == "bet" else "missed"].add(r["rule"])
                    ours = c.boundary.pop(round(c.m["open"]), None); c.boundary.clear()
                    if ours: self.files.strikes[0] += 1; self.files.strikes[1] += abs(ours / c.m["strike"] - 1)
                    self.watch(c)
            if c.m is None and c.finding is None and now >= c.next_find: c.next_find = now + 1.5; c.finding = self.pool.submit(self.find, c.name)

    def settle(self, now):
        if self.settling and self.settling.done():
            job, self.settling = self.settling, None
            try: t, result = job.result()
            except Exception as ex: self.next_settle = now + 20; self.problem("settling", ex); return
            if result not in ("yes", "no"):
                if t in self.waiting: self.waiting[t] = self.waiting.pop(t)
                return
            for r in self.files.rows:
                if r["ticker"] == t and r["status"] == "open":
                    won = (result == "yes") == (r["side"] == "YES"); price = float(r["price"]); r.update(status="settled", result=result, settled=B.iso(now), pnl=round(int(r["contracts"]) * ((1 - price) if won else -price) - float(r["fee"]), 2))
                    if r["kind"] == "bet": log(f"settled {r['rule']} {t} {'WON' if won else 'LOST'} ${r['pnl']}")
            self.files.save(); w = self.waiting.pop(t, None)
            if w: self.files.add_checks(w["checks"], result, w["open"])
        if self.settling is None and now >= self.next_settle:
            live = {c.m["ticker"] for c in self.coins.values() if c.m}; todo = list(dict.fromkeys([*self.waiting, *(r["ticker"] for r in self.files.rows if r["status"] == "open")])); todo = [t for t in todo if t not in live]
            self.next_settle = now + (5 if len(todo) < 4 else 2)
            if todo: t = todo[0]; self.settling = self.pool.submit(lambda: (t, (self.site.get(f"/markets/{t}").get("market") or {}).get("result")))

    # -- housekeeping
    def problem(self, who, ex):
        if time.time() - self.last_err >= 30: self.last_err = time.time(); log(f"{who} problem, carrying on: {type(ex).__name__} {str(ex)[:300]}")

    def chores(self, now, note):
        if self.timing and self.timing.poll() is not None: log("timing report " + ("written" if self.timing.returncode == 0 else "failed")); self.timing = None
        if self.timing is None and now >= self.next_timing:
            self.next_timing = now + TIMING_EVERY; self.timing = subprocess.Popen([sys.executable, "-B", os.path.join(os.path.dirname(os.path.abspath(__file__)), "timing.py")], preexec_fn=lambda: os.nice(15))
        if now >= self.next_flush:
            self.next_flush = now + 300; self.files.flush(); self.files.summary(note)
        if now - self.last_msg >= 900: self.last_msg = now; log(f"check ok: {note} {sum(r['kind'] == 'bet' for r in self.files.rows)} bets on file")

    def screen(self, now):
        """What the dashboard shows."""
        s = {n: dict(index=c.index if c.at and now - c.at < 5 else None, strike=c.m and c.m["strike"], left=c.m and c.m["close"] - now, odds=self.odds(c, now), book=c.book()) for n, c in self.coins.items()}
        path = os.path.join(DATA, "raw", "live.json")
        with open(path + ".tmp", "w") as fh: json.dump(dict(time=now, coins=s), fh)
        os.replace(path + ".tmp", path)

    def run(self):
        log("Version 2 coin bot started. PAPER ONLY. Watching prices for 10 minutes before any bet."); wait = 2; ready = False; pinged = shown = 0
        while True:
            now = time.time()
            if now - pinged > 30: B.still_alive(); pinged = now
            if not ready:                                                             # nothing runs on a key that could trade
                note = "Waiting for the read-only Kalshi key."
                if key_id() and os.path.exists(os.path.join(KEYS, "private.pem")):
                    try:
                        ready = can_only_read()
                        if not ready: note = "The saved key is allowed to trade, so it was refused. Make a read-only one."
                    except Exception as ex: note = "Could not confirm the key is read-only yet."; self.problem("key check", ex)
                if not ready: self.chores(now, note); time.sleep(20); continue
            try:
                if self.ws is None: self.connect()
                for x in self.ws.poll(0.1): self.hear(x)
                now = time.time(); self.windows(now); self.settle(now)
                for c in self.coins.values():
                    if c.pending: self.fill(c, now, c.book())
                if now - shown >= 1: shown = now; self.screen(now)
                if self.ws.heard and all(c.at and now - c.at < 5 for c in self.coins.values()): wait = 2
                self.chores(now, "Connected.")
            except (OSError, ConnectionError, RuntimeError, subprocess.SubprocessError) as ex:
                self.problem("live feed (reconnecting)", ex)
                if self.ws: self.ws.close()
                self.ws = None; self.chores(time.time(), "Reconnecting."); time.sleep(wait); wait = min(wait * 2, 60)
                for c in self.coins.values(): c.fresh()
            except Exception:
                self.problem("check", RuntimeError(traceback.format_exc()[-280:]))
                if self.ws: self.ws.close()
                self.ws = None; time.sleep(5)


if __name__ == "__main__":
    bot = Bot()
    if os.environ.get("BOT_BACKUP") == "1": threading.Thread(target=backup_forever, daemon=True).start()
    bot.run()
