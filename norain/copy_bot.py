"""Copy-trading PAPER bot. Mirrors everything 12 fast, high-volume Polymarket wallets do, as closely as we could really do it.

PAPER ONLY: reads public Polymarket data. No key, no wallet, no code that can place an order. The exchange these wallets use does not
accept US traders, so a good result here is a finding, not something to trade there.

Wallets: chosen once, on Sep-Nov 2026 results, before any copying: active wallets in the top third by trades per day, then the top fifth of
those by profit per dollar traded (37 wallets), then the 12 with the most dollars traded.
Copy: every buy and sell, any price, any size, in the same proportions. Each wallet is shrunk by one fixed number so that its normal day
(Sep-Nov average) comes to about $1,000. We trade at the live offers when we see the trade (looking every second or so) and pay Polymarket's
taker fee. Splits and merges ($1 for a pair of shares) are copied at $1. Whatever is left is held to the result.
Can't be copied, and counted as missed: selling shares we never had (bought before we started), empty books, combos and conversions,
anything seen more than 10 minutes late.
"Theirs" runs the same trades beside ours at their exact price with no fee. Ours minus theirs is the cost of being second.
Flattering to us: copies this small ignore the exchange's minimum order size and always fit in the book.
Rule set Dec 30, 2026, before the first copy: judge once, after 21 full days, all 12 wallets together. Keep only with a profit after fees,
open shares valued at what they could be sold for, and t >= 2 by day. No tuning and no dropping wallets before that.
Dec 30, 2026, 7 pm CT, Will's idea: wallets that traded in the last hour are now checked every second (it was every 5 for all). Only the speed changed, not what is copied.
REALISTIC BETS (Will's idea, Dec 30, 2026, about 7:15 pm CT; this is now the main record). The shrunken copies averaged 48 cents, too small to place for real. So from here
on: the first time we see a wallet buy an outcome, we buy $2.50 of it at the live offers, plus the fee. One bet per wallet per outcome: more buys of the same thing add nothing.
When the wallet sells part of what we saw it buy, we sell the same share of ours; otherwise it is held to the result. A split buys 2.50 pairs, a merge closes the same share of ours.
RULE, set before its first bet: judge once after 21 full days, all wallets together. Keep only with a profit after fees, open bets valued at what they could be sold for, and
t >= 2 by day. No tuning, no dropping wallets. The shrunken copies keep running beside it for information only and no longer get a verdict of their own.
What this loses: a wallet's big bets no longer count more than its small ones.
Only the Python standard library. Settings: BOT_DATA, BOT_BRANCH, BOT_BACKUP=1."""
import csv, datetime as dt, gzip, io, json, math, os, socket, subprocess, sys, threading, time, traceback
import urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from zoneinfo import ZoneInfo

DATA = os.environ.get("BOT_DATA", "/home/bot/copy-data"); BRANCH = os.environ.get("BOT_BRANCH", "copy-data"); F = lambda n: os.path.join(DATA, n)
API, GAMMA, CLOB = "https://data-api.polymarket.com/v2", "https://gamma-api.polymarket.com", "https://clob.polymarket.com"
WALLETS = {   # address: (name, dollars traded Sep-Nov)
    "0x5268527977f700f9bf9b6d5cd843859e4e70135d": ("HomeRunHazard", 144096300), "0xf0318c32136c2db7fec88b84869aee6a1106c80c": ("BreakTheBank", 110961500),
    "0x0d6a1ada6d7ff785ab4b7263d9ce8e2baa85aa98": ("keeptheblueflag", 69192630), "0x224a89dbe0db0d6124b335edabd15b3f877da3d5": ("wr0ngw4yb3tt0r", 48456670),
    "0xa38a455bbdd4b68486548b7e19da99903f4f821d": ("takeormake", 31301840), "0xed446954680979932092e970b443e6ae61e34f76": ("iii252", 20406800),
    "0x4ebc2722adc772bde8680792d0a6fdf15499a33d": ("aaaa298", 19077610), "0x684baa57c338c2549aec0aa3f034f695d72a8409": ("monkeymashing", 18352150),
    "0xc8ab97a9089a9ff7e6ef0688e6e591a066946418": ("ArmageddonRew", 17638480), "0xbca08c1bc204a34f2fddbe47b438b9bd42ac9705": ("Crevanor", 15319710),
    "0xc69bd5567b40ef4d11922eaa57e1f9be1c642076": ("vtcchampion52", 15236860), "0xc53375ff94e96100f2b30a4b5775db35218d69a9": ("dangerously", 15168110)}
SCALE = {w: 1000 * 91 / v for w, (_, v) in WALLETS.items()}
LOOK, QUIET, TOO_LATE, OVERLAP, SETTLE, MARK, SAVE, BACKUP, NEED_DAYS = 1, 5, 600, 180, 300, 60, 60, 1200, 21
SUMS = ("copied", "missed_usd", "copied_usd", "fees", "cash", "their_cash")   # running totals per wallet
BET = 2.50; CENTRAL = ZoneInfo("America/Chicago"); side_job, pending = ThreadPoolExecutor(1), dict(job=None, next=0.0)
S, markets, lags, due = {}, {}, [], {}


def log(*a): print(*a, flush=True)
def day(t=None): return time.strftime("%Y-%m-%d", time.gmtime(t))


class Slow(Exception): pass


def get(url, params=None, body=None, tries=3):
    """JSON; None if it doesn't exist. Backs off when asked to."""
    url += "?" + urllib.parse.urlencode(params, doseq=True) if params else ""; last = None; h = {"User-Agent": "paper-copy-study/1.0", "Accept": "application/json", "Content-Type": "application/json"}
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, None if body is None else json.dumps(body).encode(), h), timeout=15) as r: return json.load(r)
        except urllib.error.HTTPError as ex:
            if ex.code in (400, 404, 422): return None
            last = ex; w = ex.headers.get("Retry-After") if ex.headers else None; time.sleep(min(float(w), 20) if w and w.isdigit() else 1 + k)
        except (OSError, ValueError) as ex: last = ex; time.sleep(1 + k)
    raise Slow(f"{url[:70]}: {last}")


def listed(x):
    try: return json.loads(x) if isinstance(x, str) else x or []
    except ValueError: return []


def chunks(xs, n): xs = list(xs); return [xs[i:i + n] for i in range(0, len(xs), n)]


def books(tokens):
    """{token: (offers to sell to us, bids to buy from us)}, best first."""
    out = {}
    for c in chunks(tokens, 100):
        for b in get(CLOB + "/books", body=[{"token_id": t} for t in c]) or []:
            side = lambda k, r: sorted(((float(x["price"]), float(x["size"])) for x in b.get(k) or []), reverse=r)[:40]
            out[str(b.get("asset_id"))] = (side("asks", False), side("bids", True))
    return out


def details(cids, closed):
    """Market details from Gamma for these condition ids."""
    out = {}
    for c in chunks(cids, 25):
        for m in get(GAMMA + "/markets", {"condition_ids": c, "closed": closed, "limit": 100}) or []: out[str(m.get("conditionId", "")).lower()] = m
    return out


def learn_markets(cids):
    """Remember each market's two shares and fee rate (unknown fee: assume the highest)."""
    need = {c for c in cids if c not in markets}
    for closed in ("false", "true"):
        for c, m in (details(need - set(markets), closed) if need - set(markets) else {}).items():
            r = (m.get("feeSchedule") or {}).get("rate"); markets[c] = dict(tokens=[str(t) for t in listed(m.get("clobTokenIds"))], fee=0.0 if m.get("feesEnabled") is False else 0.05 if r is None else float(r))
    if len(markets) > 20000:
        for c in list(markets)[:10000]: del markets[c]


def walk(levels, shares):
    """(money, shares filled) walking the book."""
    left, money = shares, 0.0
    for p, q in levels:
        x = min(q, left); money += x * p; left -= x
        if left <= 1e-12: break
    return money, shares - left


# ---------------------------------------------------------------- copying

def trade(w, x, book):
    """Copy one thing the wallet did. Returns (what happened, our price)."""
    a = S["w"][w]; kind, side, tok, cid = x.get("type"), x.get("side"), str(x.get("token_id") or ""), str(x.get("condition_id") or "").lower(); n = float(x.get("size") or 0) * SCALE[w]; p = float(x.get("price") or 0)
    usd = n * p if kind == "TRADE" else n; m = markets.get(cid); pos = a["pos"]; late = time.time() - x["timestamp"] > TOO_LATE
    def miss(why): a["missed_usd"] += usd; a["why"][why] = a["why"].get(why, 0) + 1; return why, None
    def add(t, k): h = pos.setdefault(t, [0.0, cid]); h[0] += k; (pos.pop(t) if abs(h[0]) < 1e-9 else None)
    if n <= 0: return "nothing", None
    if x.get("is_combo") or not m or len(m["tokens"]) != 2: return miss("combo or unknown market")
    if late: return miss("seen too late")
    have = lambda t: pos.get(t, [0.0])[0]
    if kind in ("SPLIT", "MERGE"):
        k = n if kind == "SPLIT" else min([n] + [have(t) for t in m["tokens"]])
        if k <= 0: return miss("merged shares we never had")
        for t in m["tokens"]: add(t, k if kind == "SPLIT" else -k)
        for c in ("cash", "their_cash"): a[c] += -k if kind == "SPLIT" else k
        if k < n: a["missed_usd"] += n - k
        a["copied"] += 1; a["copied_usd"] += k; return kind.lower(), 1.0
    if kind != "TRADE": return miss("conversion or other")
    if tok not in m["tokens"]: return miss("combo or unknown market")
    k = n if side == "BUY" else min(n, have(tok))
    if k <= 1e-9: return miss("sold shares we never had")
    money, got = walk((book.get(tok) or ([], []))[0 if side == "BUY" else 1], k)
    if got <= 1e-9: return miss("nobody to trade with")
    q = money / got; fee = got * m["fee"] * q * (1 - q); sign = -1 if side == "BUY" else 1; add(tok, -sign * got)
    a["cash"] += sign * money - fee; a["their_cash"] += sign * got * p; a["fees"] += fee; a["copied"] += 1; a["copied_usd"] += got * p; a["missed_usd"] += (n - got) * p
    return side.lower(), q


def spend(levels, usd):
    """(money, shares) buying up to this many dollars from the offers, cheapest first."""
    left, got = usd, 0.0
    for p, q in levels:
        x = min(q, left / p) if p > 0 else 0; got += x; left -= x * p
        if left <= 1e-9: break
    return usd - left, got


def realistic(w, x, book, held):
    """The same trade as a $2.50 bet. `held` is what the shrunken copy owned just before it, so we know what share of the position the wallet is selling."""
    R = S["real"]; a = R["w"][w]; kind, side, tok, cid = x.get("type"), x.get("side"), str(x.get("token_id") or ""), str(x.get("condition_id") or "").lower(); n = float(x.get("size") or 0) * SCALE[w]; p = float(x.get("price") or 0); m = markets.get(cid); pos = a["pos"]
    if x["timestamp"] < R["start"] or n <= 0 or x.get("is_combo") or not m or len(m["tokens"]) != 2 or time.time() - x["timestamp"] > TOO_LATE: return
    why = lambda k: a["why"].__setitem__(k, a["why"].get(k, 0) + 1)
    def cut(t, k): h = pos[t]; h[2:] = [x * (1 - k / h[0]) for x in h[2:]]; h[0] -= k; (pos.pop(t) if pos[t][0] < 1e-9 else None)
    if kind == "SPLIT":
        if any(t in pos for t in m["tokens"]): return why("already had a bet on it")
        for t in m["tokens"]: pos[t] = [BET, cid, BET / 2]
        a["cash"] -= BET; a["their_cash"] -= BET; a["copied"] += 1; a["copied_usd"] += BET
    elif kind == "MERGE":
        both, ours = min(held.get(t, 0) for t in m["tokens"]), min(pos.get(t, [0])[0] for t in m["tokens"])
        if both > 0 and ours > 0:
            k = ours * min(n / both, 1); a["cash"] += k; a["their_cash"] += k
            for t in m["tokens"]: cut(t, k)
    elif kind == "TRADE" and tok in m["tokens"]:
        asks, bids = book.get(tok) or ([], []); fee = lambda got, q: got * m["fee"] * q * (1 - q)
        if side == "BUY":
            if tok in pos: return why("already had a bet on it")
            money, got = spend(asks, BET)
            if got <= 1e-9 or money < BET * 0.8: return why("not enough on offer")
            f = fee(got, money / got); pos[tok] = [got, cid, money]; a["cash"] -= money + f; a["their_cash"] -= got * p; a["fees"] += f; a["copied"] += 1; a["copied_usd"] += money
        elif tok in pos and held.get(tok, 0) > 0:
            k = pos[tok][0] * min(n / held[tok], 1); money, got = walk(bids, k)
            if got <= 1e-9: return why("nobody to sell to")
            f = fee(got, money / got); a["cash"] += money - f; a["their_cash"] += got * p; a["fees"] += f; cut(tok, got)


def fetch(w):
    """Everything new this wallet did, oldest first."""
    since = max(S["w"][w]["seen_to"], S["start"]) - OVERLAP; out, cur = [], None
    for _ in range(12):
        r = get(API + "/activity", {"user": w, "limit": 500, "start": int(since), **({"cursor": cur} if cur else {})}) or {}; out += r.get("data") or []
        cur = (r.get("pagination") or {}).get("next_cursor")
        if not cur or not (r["pagination"].get("has_more")): break
    else: log(f"{WALLETS[w][0]}: more trades than we can read in one look")
    return sorted(out, key=lambda x: x["timestamp"])


def look(raw):
    """One pass over the wallets: find what's new, get live prices for all of it at once, copy it."""
    new = []; start = time.monotonic()
    with ThreadPoolExecutor(6) as ex: jobs = {w: ex.submit(fetch, w) for w in WALLETS if start >= due.get(w, 0)}
    for w, j in jobs.items():
        due[w] = start + (0 if time.time() - S["w"][w]["seen_to"] < 3600 else QUIET)
        try: xs = j.result()
        except Slow as e: log("a wallet lookup failed, carrying on:", e); continue
        keys = S["w"][w]["keys"]
        for x in xs:
            if x["timestamp"] < S["start"] or x.get("type") in ("REDEEM", "REWARD", "YIELD", "MAKER_REBATE", "TAKER_REBATE", "REFERRAL_REWARD", "TIP"): continue
            k = "|".join(str(x.get(c)) for c in ("transaction_hash", "type", "condition_id", "side", "token_id", "size", "price"))
            if k not in keys: new.append((w, k, x))
    if not new: return 0
    now = time.time(); b = books({str(x["token_id"]) for _, _, x in new if x.get("type") == "TRADE" and x.get("token_id")}); seen = time.time()
    learn_markets({str(x.get("condition_id") or "").lower() for _, _, x in new})
    for w, k, x in new:                                          # nothing is marked as done until its prices are in hand
        a = S["w"][w]; a["keys"][k] = x["timestamp"]; a["seen_to"] = max(a["seen_to"], x["timestamp"]); lags.append(seen - x["timestamp"]); c = str(x.get("condition_id") or "").lower(); held = {t: a["pos"].get(t, [0.0])[0] for t in (markets.get(c) or {}).get("tokens", [])}; what, q = trade(w, x, b)
        try: realistic(w, x, b, held)
        except Exception: log("realistic copy failed, carrying on:\n" + traceback.format_exc())
        raw.append(f"{x['timestamp']},{seen:.0f},{WALLETS[w][0]},{x.get('type')},{x.get('side')},{x.get('token_id')},{x.get('size')},{x.get('price')},{what},{'' if q is None else round(q, 4)}\n")
    del lags[:-5000]
    for a in S["w"].values():
        if len(a["keys"]) > 500: a["keys"] = {k: t for k, t in a["keys"].items() if t > a["seen_to"] - OVERLAP - 60}
    return len(new)


def settle():
    """Pay out finished markets."""
    held = {}
    for A in (S["w"], S["real"]["w"]):
        for a in A.values():
            for t, (n, c, *_) in a["pos"].items(): held.setdefault(c, []).append((a, t, n))
    count = 0
    for c, m in details(held, "true").items():
        try: pr = [float(v) for v in listed(m.get("outcomePrices"))]
        except (TypeError, ValueError): continue
        tk = [str(t) for t in listed(m.get("clobTokenIds"))]
        if c not in held or not m.get("closed") or len(pr) != 2 or len(tk) != 2 or abs(sum(pr) - 1) > 0.02 or not (max(pr) > 0.99 or abs(pr[0] - 0.5) < 1e-6): continue
        for a, t, n in held[c]:
            if t not in tk: continue
            v = n * round(pr[tk.index(t)], 1); a["cash"] += v; a["their_cash"] += v; del a["pos"][t]; count += 1
            if any(a is x for x in S["real"]["w"].values()): z = S["real"].setdefault("done", [0, 0]); z[0] += 1; z[1] += v > n * .5 + 1e-9
    return count


def today(): return dt.datetime.now(CENTRAL).date().isoformat()


def recount():
    """Once a minute, without holding up the copying: the prices are fetched on the side, and the adding up happens here when they are in."""
    if pending["job"] is None:
        if time.monotonic() >= pending["next"]: pending.update(next=time.monotonic() + MARK, job=side_job.submit(books, {t for A in (S["w"], S["real"]["w"]) for a in A.values() for t in a["pos"]}))
    elif pending["job"].done():
        job, pending["job"] = pending["job"], None; mark(job.result())


def mark(b=None):
    """Value everything still held at what it could be sold for now, and note each wallet's running profit for the day."""
    b = b if b is not None else books({t for A in (S["w"], S["real"]["w"]) for a in A.values() for t in a["pos"]}); d = day(); R = S["real"]; last = sum(a["snap"].get("cash", 0) + a["snap"].get("open_value", 0) for a in R["w"].values())
    for w, a, days in [(w, a, S["days"]) for w, a in S["w"].items()] + [(w, a, S["real"]["days"]) for w, a in S["real"]["w"].items()]:
        v = 0.0
        for t, h in a["pos"].items():
            if t in b: h[2:] = [walk(b[t][1], h[0])[0]]                    # bought while the prices were on their way: use what we paid for it
            v += h[2] if len(h) > 2 else 0.0
        a["open_value"] = v; a["snap"] = {k: a[k] for k in (*SUMS, "open_value")}
        days.setdefault(d, {})[WALLETS[w][0]] = [round(a["cash"] + v, 2), round(a["their_cash"] + v, 2), round(a["copied_usd"], 2)]
    if today() not in R.setdefault("midnight", {}): R["midnight"] = {today(): 0.0 if dt.datetime.fromtimestamp(R["start"], CENTRAL).date().isoformat() == today() else last}; R["done"] = [0, 0]      # the profit when the day began, Central time


# ---------------------------------------------------------------- results

def write(path, data):
    with open(path + ".tmp", "wb") as fh: fh.write(data); fh.flush(); os.fsync(fh.fileno())
    os.replace(path + ".tmp", path)


def load():
    global S
    try: S = json.load(gzip.open(F("copy_state.json.gz"), "rt"))
    except FileNotFoundError: S = dict(start=int(time.time()), w={}, days={})
    except (OSError, ValueError, EOFError): raise SystemExit("copy_state.json.gz looks damaged. Stopping instead of overwriting it.")
    for w in WALLETS: S["w"].setdefault(w, {**{k: 0.0 for k in SUMS}, "copied": 0, "seen_to": S["start"], "keys": {}, "pos": {}, "why": {}, "open_value": 0.0, "snap": {}})
    R = S.setdefault("real", dict(start=int(time.time()), w={}, days={}))
    for w in WALLETS: R["w"].setdefault(w, {**{k: 0.0 for k in SUMS}, "copied": 0, "pos": {}, "why": {}, "open_value": 0.0, "snap": {}})


def by_day(D):
    """[our change that day, all wallets] for full days only (not the first or today)."""
    ds = sorted(D); tot = {d: sum(v[0] for v in D[d].values()) for d in ds}; return [tot[b] - tot[a] for a, b in zip(ds, ds[1:]) if b < day()]


def report():
    A, old = S["real"]["w"], S["w"]; q = sorted(lags); ch = by_day(S["real"]["days"]); n = len(ch); m = sum(ch) / n if n else 0; sd = math.sqrt(sum((c - m) ** 2 for c in ch) / (n - 1)) if n > 2 else 0; t = m / (sd / math.sqrt(n)) if sd else 0
    def line(name, xs):
        c = lambda k: sum(a["snap"].get(k, 0) for a in xs); o, u = c("cash") + c("open_value"), c("copied_usd"); th = c("their_cash") + c("open_value"); pc = lambda v: f"{100 * v / u:+.2f}%" if u else "--"
        return f"| {name} | {c('copied'):,.0f} | {u:,.0f} | {o:+,.2f} ({pc(o)}) | {th:+,.2f} ({pc(th)}) | {c('fees'):,.2f} | {sum(len(a['pos']) for a in xs):,} |"
    why = {}
    for a in A.values():
        for k, v in a["why"].items(): why[k] = why.get(k, 0) + v
    L = ["# Copying everything 12 fast Polymarket wallets do: PAPER results", "", f"Last good check {time.strftime('%Y-%m-%d %H:%M', time.gmtime())} UTC. Started {day(S['real']['start'])}. Fake money, live prices, fees included. Every bet is ${BET:.2f}, one per wallet per outcome.", "",
         "| Wallet | Bets | $ bet | Our profit ($) | At their prices, no fee ($) | Fees ($) | Still open |", "|---|---|---|---|---|---|---|", line("**all**", A.values())] + [line(WALLETS[w][0], [A[w]]) for w in WALLETS]
    L += ["", "Percentages are per dollar bet. Shares still held are counted at what they could be sold for about a minute ago.", "",
          f"Judge once after {NEED_DAYS} full days ({n} so far): keep only with a profit after fees and t >= 2 by day (now {t:+.1f}). No tuning and no dropping wallets before that.",
          f"Still holding {sum(len(a['pos']) for a in A.values()):,} positions worth ${sum(a['open_value'] for a in A.values()):,.2f}."]
    if q: L.append(f"We see a trade a usual {q[len(q) // 2]:.0f} seconds after it happens (slowest tenth: {q[9 * len(q) // 10]:.0f}s or more).")
    y = lambda k: sum(a["snap"].get(k, 0) for a in old.values()); L += ["", f"For information, the old shrunken copies (each wallet's normal day made about $1,000, since {day(S['start'])}): {y('copied'):,.0f} copied, ${y('copied_usd'):,.0f} traded, profit {y('cash') + y('open_value'):+,.2f}, at the wallets' own prices {y('their_cash') + y('open_value'):+,.2f}."]
    if why: L += ["", "Passed over: " + ", ".join(f"{k} {v:,}" for k, v in sorted(why.items(), key=lambda z: -z[1])) + "."]
    write(F("copy_summary.md"), ("\n".join(L) + "\n").encode())
    b = io.StringIO(newline=""); c = csv.writer(b); c.writerow(["day", "wallet", "our_profit", "their_profit", "usd_traded"]); c.writerows([d, w, *v] for d in sorted(S["real"]["days"]) for w, v in S["real"]["days"][d].items()); write(F("copy_days.csv"), b.getvalue().encode())
    z = lambda k: sum(a["snap"].get(k, 0) for a in A.values()); write(F("live.json"), json.dumps(dict(time=time.time(), profit=z("cash") + z("open_value"), theirs=z("their_cash") + z("open_value"), copied=z("copied"), shrunk=y("cash") + y("open_value"), today=z("cash") + z("open_value") - sum(S["real"].get("midnight", {}).values()), done=S["real"].get("done", [0, 0]))).encode())


def save(raw):
    write(F("copy_state.json.gz"), gzip.compress(json.dumps(S).encode(), 4))
    if raw:
        os.makedirs(F("raw"), exist_ok=True)
        with gzip.open(F(f"raw/{day()}.csv.gz"), "at") as fh: fh.writelines(raw)      # every copy, kept on the server only
        raw.clear()


def git(*a): return subprocess.run(["git", "-C", DATA, *a], capture_output=True, text=True, timeout=90, env=dict(os.environ, GIT_TERMINAL_PROMPT="0"))


def backup_forever():
    time.sleep(150)
    while True:
        try:
            git("add", "--", "copy_summary.md", "copy_days.csv")
            if git("diff", "--cached", "--quiet").returncode: git("commit", "-qm", "Copy paper results [skip ci]")
            r = git("push", "-q", "origin", f"HEAD:refs/heads/{BRANCH}"); log("backed up to GitHub" if not r.returncode else "backup: push failed, will retry: " + r.stderr.strip()[-300:])
        except (OSError, subprocess.SubprocessError) as ex: log("backup failed, will retry:", ex)
        time.sleep(BACKUP)


def still_alive():
    addr = os.environ.get("NOTIFY_SOCKET")
    if not addr: return
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as s: s.settimeout(0.5); s.connect("\0" + addr[1:] if addr[0] == "@" else addr); s.sendall(b"WATCHDOG=1")
    except OSError: pass


def main():
    try: os.nice(10)                                             # the coin bots watch every second; they go first
    except OSError: pass
    os.makedirs(DATA, exist_ok=True); load(); log(f"copy paper bot started: {sum(a['copied'] for a in S['w'].values()):,} copied so far. PAPER ONLY.")
    if os.environ.get("BOT_BACKUP") == "1": threading.Thread(target=backup_forever, daemon=True).start()
    jobs = {"settle": [SETTLE, 0.0, settle], "recount": [0, 0.0, recount]}; raw, next_save, next_log, n = [], 0.0, 0.0, 0
    while True:
        start = time.monotonic()
        try: n += look(raw)
        except Slow as ex: log("Polymarket slow or unreachable, carrying on:", ex)
        except Exception: log("look failed, carrying on:\n" + traceback.format_exc())
        still_alive()
        for name, j in jobs.items():
            if start < j[1]: continue
            j[1] = start + j[0]
            try: j[2]()
            except Slow as ex: log(f"{name}: slow, will retry:", ex)
            except Exception: log(f"{name} failed, will retry:\n" + traceback.format_exc())
            still_alive()
        if start >= next_save: report(); save(raw); next_save = start + SAVE
        if start >= next_log: log(f"check ok: {n} new things copied or missed since the last note, {sum(len(a['pos']) for a in S['w'].values())} positions held"); n = 0; next_log = start + 300
        if "once" in sys.argv: return
        time.sleep(max(0.2, LOOK - (time.monotonic() - start)))


if __name__ == "__main__": main()
