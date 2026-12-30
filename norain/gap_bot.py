"""WATCHER, paper only: do Kalshi and Polymarket US ever sell the two sides of the same question for less than $1 together? Public data, no key, no orders.

What it compares (only pairs whose written rules match, read Dec 30, 2026):
  coins  the same coin, moment and level. Both settle on the average of the last 60 CF Benchmarks prices: the 15-minute markets, and the hourly levels nearest the price.
  games  the winner of the same NBA, NHL, NFL and college game, from 3 hours before the start. A game cancelled for good settles at each exchange's own "fair price".
Left out on purpose: temperatures (Kalshi settles on The Weather Company, Polymarket US on the National Weather Service) and esports (none live on Polymarket US).

THE TRAP, found in the tryout before this ever ran on the server: Polymarket US's free feed hands out copies up to 30 seconds old. Comparing those with Kalshi's live
prices "found" 40 gaps in 5 minutes, all of them just old news. So this looks at a market only at the moment its copy is renewed (at most 1 second old), once per 30 seconds
or so, and reads Kalshi's live order book at the same instant. Anything older is thrown away. We don't trick their cache; their live feed needs an account.
So it can say how often prices disagree, not how long a gap lasts. It is an upper limit: some gaps will only be one exchange a second ahead of the other.

A gap: both sides together, after both fees (Polymarket's year-end fee rebate ignored), leave 1c or more a contract. The money figure uses Kalshi's book read AGAIN 2 seconds
later, up to $200 a gap, one gap per market per 5 minutes. After the result, it checks that the pair really paid $1.

Rule, set Dec 30, 2026 before the first look on the server: judge once after 14 full days. Go on (Will opens a Polymarket US account for its live feed, still paper) only if the
money figure averages $17 a day or more (about the $500 a month he is after) and 10 of the 14 days had one. Otherwise stop. No loosening of the marks."""
import collections, csv, datetime as dt, io, json, os, re, subprocess, threading, time, traceback, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
import norain_bot as N

DATA = os.environ.get("BOT_DATA", "/tmp/gap-data"); BRANCH = os.environ.get("BOT_BRANCH", "gap-data"); utc = dt.timezone.utc; P_BASE = "https://gateway.polymarket.us/v1"; F = lambda n: os.path.join(DATA, n)
K_BASE = N.BASES[0]; K_FEE, P_FEE, MIN_EDGE, MAX_USD, FRESH, AGAIN = 0.07, 0.0695, 0.01, 200, 1, 300
COINS = ["BTC", "ETH", "SOL", "XRP", "DOGE", "BNB", "HYPE", "ZEC"]; HOURLY = ["BTC", "ETH", "SOL", "XRP"]; GAMES = dict(nba="KXNBAGAME", nhl="KXNHLGAME", nfl="KXNFLGAME", cfb="KXNCAAFGAME", cbb="KXNCAAMBGAME")
FIELDS = ["seen", "kind", "group", "leg1", "leg2", "cost_with_fees", "best_edge", "usd_at_first", "profit_at_first", "usd_after_2s", "profit_after_2s", "copy_age_s", "minutes_left", "paid"]
log = N.log; iso = lambda t: dt.datetime.fromtimestamp(t, utc).isoformat(timespec="seconds"); stamp = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp(); pool = ThreadPoolExecutor(6)
num = lambda x: float(x) if x not in (None, "") else None


class Slow(Exception): pass


def http(url, heads=False):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "kalshi-paper-bot/gap", "Accept": "application/json"}), timeout=8) as r: b = json.load(r); return (b, r.headers) if heads else b
    except (OSError, ValueError) as ex: raise Slow(f"{url.split('?')[0][-60:]} {type(ex).__name__} {getattr(ex, 'code', '')}")


pol = lambda path, p=(): http(P_BASE + path + "?" + urllib.parse.urlencode(list(p)))
gate, quiet, listed, asked = threading.Lock(), dict(next=0.0, until=0.0, wait=30), {}, {}


def kal(path, **p):
    """Every request to Kalshi goes through here: never two within 0.4 seconds, and after a "too many requests" we stay away for 30 seconds, then 60, up to 10 minutes.
    The coin bots share this server's address, so they come first. (Fixed Dec 30, 2026: the first version asked for its lists too fast and kept being refused.)"""
    with gate:
        if time.time() < quiet["until"]: raise Slow("waiting, Kalshi asked us to slow down")
        time.sleep(min(max(quiet["next"] - time.time(), 0), 1)); quiet["next"] = time.time() + 0.4
    try: b = http(K_BASE + path + "?" + urllib.parse.urlencode(p))
    except Slow as ex:
        with gate:
            if "429" in str(ex) and time.time() >= quiet["until"]: quiet["until"] = time.time() + quiet["wait"]; log(f"Kalshi asked us to slow down, staying away for {quiet['wait']}s"); quiet["wait"] = min(quiet["wait"] * 2, 600)
        raise
    return b


def kalshi_lists(now):
    """Refreshes ONE of Kalshi's lists per call, the most overdue one, and keeps the rest: 15-minute markets once a window, hourly levels every 5 minutes, games every half hour."""
    w = now // 900; plan = [(f"KX{c}15M", "15m", w) for c in COINS] + [(f"KX{c}D", "hour", now // 300) for c in HOURLY] + [(g, "games", now // 1800) for g in GAMES.values()]
    todo = sorted((x for x in plan if listed.get(x[0], (None,))[0] != x[2]), key=lambda x: asked.get(x[0], 0))
    if not todo: return False
    name, kind, turn = todo[0]; asked[name] = now
    if kind == "games":
        got, cur = [], None
        for _ in range(4):
            x = kal("/events", series_ticker=name, status="open", with_nested_markets="true", limit=200, **({"cursor": cur} if cur else {})); got += x.get("events") or []; cur = x.get("cursor")
            if not cur: break
    else: got = kal("/markets", series_ticker=name, status="open", **(dict(limit=20) if kind == "15m" else dict(min_close_ts=int(now), max_close_ts=int(now) + 3700, limit=1000))).get("markets") or []
    if kind == "15m" and not any(stamp(m["open_time"]) <= now < stamp(m["close_time"]) and m.get("floor_strike") for m in got): turn = -1      # not opened yet, or no target yet: ask again next round
    keep = ("ticker", "event_ticker", "open_time", "close_time", "floor_strike", "strike_type", "yes_bid_dollars", "yes_ask_dollars", "rules_primary", "rules_secondary")
    listed[name] = (turn, got if kind == "games" else [{k: m.get(k) for k in keep} for m in got]); quiet["wait"] = 30
    return True


rule = lambda m: " ".join(str(m.get(k) or "") for k in ("rules_primary", "rules_secondary", "description"))
fee = lambda venue, p: (K_FEE if venue == "K" else P_FEE) * p * (1 - p)


# ---------------------------------------------------------------- what to compare.  One entry: (venue, id, meaning).  Coins: meaning = the level.  Games: "A" or "B".
def coin_groups(now):
    """{("BTC", end time): {(venue, id): level}}. A market is used only if its text names the CF Benchmarks index."""
    G = collections.defaultdict(dict)
    for c in COINS:
        for m in listed.get(f"KX{c}15M", (0, []))[1]:
            z = stamp(m["close_time"])
            if m.get("floor_strike") and m.get("strike_type") == "greater_or_equal" and stamp(m["open_time"]) <= now < z and "CF Benchmarks" in rule(m): G[c, z][("K", m["ticker"])] = float(m["floor_strike"])
        if c in HOURLY:
            for m in listed.get(f"KX{c}D", (0, []))[1]:
                b, a = num(m.get("yes_bid_dollars")), num(m.get("yes_ask_dollars"))
                if m.get("strike_type") == "greater" and m.get("floor_strike") is not None and b is not None and a is not None and a >= 0.06 and b <= 0.94 and "CF Benchmarks" in rule(m):
                    s = str(m["floor_strike"]); step = 10 ** -len(s.split(".")[1]) if "." in s else 0; G[c, stamp(m["close_time"])][("K", m["ticker"])] = round(float(s) + step, 8)      # "above 48,499.99" is "at or above 48,500"
    off = 0
    while True:
        ms = pol("/markets", [("active", "true"), ("closed", "false"), ("categories", "crypto"), ("limit", 500), ("offset", off)]).get("markets") or []; off += len(ms)
        for m in ms:
            a = m.get("assetPriceTerms") or {}; c = ((a.get("asset") or {}).get("symbol") or "").upper(); up = a.get("marketType") == "ASSET_PRICE_MARKET_TYPE_UP_DOWN"
            if c not in COINS or not (up or a.get("marketType") == "ASSET_PRICE_MARKET_TYPE_ABOVE_BELOW") or not a.get("windowEnd") or "CF Benchmarks" not in rule(m): continue
            z = stamp(a["windowEnd"]); level = num((a.get("priceToBeat" if up else "strike") or {}).get("value"))
            if level is None or not now < z <= now + 3700 or (up and a.get("windowStart") and stamp(a["windowStart"]) > now) or (not up and "simple average" not in rule(m)): continue
            G[c, z][("P", m["slug"])] = level
        if len(ms) < 500: break
    out = {}
    for (c, z), v in G.items():                                      # one entry per question that both exchanges list at exactly the same level
        by = {lv: i for (e, i), lv in v.items() if e == "K"}; same = [(lv, by[lv], i) for (e, i), lv in v.items() if e == "P" and lv in by]
        for lv, k, i in same: out[f"{c} {lv:g}", z] = {("P", i): "A", ("K", k): "A"}
    return out


clean = lambda s: re.sub(r"[^a-z0-9 ]", "", re.sub(r"\bst\.?$", "state", (s or "").lower().strip())).strip()


def poly_games(now):
    """{(league, date): [(slug, start, long team, short team, codes)]}. Slow (about 70 pages), so it runs every two hours."""
    out, off = collections.defaultdict(list), 0
    while off < 80000:
        ms = pol("/markets", [("active", "true"), ("closed", "false"), ("categories", "sports"), ("limit", 500), ("offset", off)]).get("markets") or []; off += len(ms)
        for m in ms:
            p = m["slug"].split("-"); d = re.search(r"\d{4}-\d\d-\d\d", m["slug"]); side = {s.get("long"): (s.get("team") or {}).get("name") for s in m.get("marketSides") or []}
            if p[0] != "aec" or p[1] not in GAMES or not d or not m.get("gameStartTime") or not side.get(True) or not side.get(False): continue
            t = stamp(m["gameStartTime"]); q = re.search(r"event (\S+) .*? vs (\S+) ", m.get("question") or "")
            if now - 5 * 3600 < t < now + 30 * 3600: out[p[1], d.group()].append((m["slug"], t, side[True], side[False], q.groups() if q else ("", "")))
        if len(ms) < 500: break
        N.still_alive(); time.sleep(0.15)
    return out


def game_groups(now, games):
    """{("nba 26DEC30NOPDET", start): {(venue, id): "A" or "B"}}: A is Polymarket's long team. Both teams must match by name or by letters, or the game is left out."""
    G, left = {}, 0
    for lg, series in GAMES.items():
        ev = listed.get(series, (0, []))[1]
        for e in ev:
            m = re.match(r"\w+-(\d\d[A-Z]{3}\d\d)([A-Z0-9]+)$", e["event_ticker"]); ms = e.get("markets") or []
            if not m or len(ms) != 2: continue
            day = dt.datetime.strptime(m.group(1).title(), "%y%b%d").strftime("%Y-%m-%d"); names = [(x["ticker"], x["ticker"].rsplit("-", 1)[1], clean(x.get("yes_sub_title"))) for x in ms]; hit = []
            for slug, t, a, b, (ca, cb) in games.get((lg, day), []):
                fit = (lambda n, team, code: bool(n[2]) and (clean(team) == n[2] or clean(team).startswith(n[2] + ("" if len(n[2].split()[-1]) == 1 else " ")))) if lg in ("nba", "nfl") else (lambda n, team, code: clean(team) == n[2] or (lg == "nhl" and n[1] == code))
                for x, y in (names, names[::-1]):
                    if fit(x, a, ca) and fit(y, b, cb) and not (fit(y, a, ca) or fit(x, b, cb)): hit.append((slug, t, x[0], y[0]))
            if len(hit) == 1: slug, t, x, y = hit[0]; G[f"{lg} {m.group(1)}{m.group(2)}", t] = {("P", slug): "A", ("K", x): "A", ("K", y): "B"}
            elif games.get((lg, day)): left += 1
    return G, left


# ---------------------------------------------------------------- prices
def poly_book(slug):
    """({"yes": asks, "no": asks}, age of this copy in seconds, seconds until it is renewed)."""
    b, h = http(f"{P_BASE}/markets/{slug}/book", True); age = float(h.get("Age") or 0); m = re.search(r"max-age=(\d+)", h.get("Cache-Control") or ""); d = b.get("marketData") or {}
    x = lambda side, f: sorted((round(f(float(o["px"]["value"])), 6), float(o["qty"])) for o in d.get(side) or []) if d.get("state") == "MARKET_STATE_OPEN" else []
    return {"yes": x("offers", lambda p: p), "no": x("bids", lambda p: 1 - p)}, age, max((int(m.group(1)) if m else 30) - age, 0)


def kalshi_book(ticker):
    """Buying one side means taking the other side's bids."""
    ob = kal(f"/markets/{ticker}/orderbook", depth=20); ob = ob.get("orderbook_fp") or ob.get("orderbook") or {}; return {s: [(round(1 - p, 6), q) for p, q in N.bids(ob, o)] for s, o in (("yes", "no"), ("no", "yes"))}


def best_pair(group, books):
    """The cheapest "A happens" plus the cheapest "A doesn't happen" across the exchanges: (edge after fees, leg, leg), a leg being (venue, id, side). Always one leg on each."""
    yes, no = [], []
    for (v, i), mean in group.items():
        for side in ("yes", "no"):
            if books[v, i][side]: ((yes if (side == "yes") == (mean == "A") else no)).append((v, i, side))
    price = lambda l: books[l[:2]][l[2]][0][0]; out = [(1 - price(a) - price(b) - fee(a[0], price(a)) - fee(b[0], price(b)), a, b) for a in yes for b in no if a[0] != b[0]]
    return max(out, default=None)


def walk(l1, l2, books):
    """How much could be bought, up to $200, while each pair still leaves 1c after fees: (dollars, profit)."""
    a, b = ([list(x) for x in books[l[:2]][l[2]]] for l in (l1, l2)); usd = gain = 0.0; i = j = 0
    while i < len(a) and j < len(b):
        p, q = a[i][0], b[j][0]; f = fee(l1[0], p) + fee(l2[0], q); e = 1 - p - q - f
        if e < MIN_EDGE - 1e-9: break
        n = min(a[i][1], b[j][1], (MAX_USD - usd) / (p + q + f)); usd += n * (p + q + f); gain += n * e; a[i][1] -= n; b[j][1] -= n
        if usd >= MAX_USD - 0.01: break
        i += a[i][1] <= 1e-9; j += b[j][1] <= 1e-9
    return round(usd, 2), round(gain, 2)


# ---------------------------------------------------------------- the record
S = dict(rows=[], days={}); due_at, last_gap, price_of = {}, {}, {}
ident = lambda l: f"{'Kalshi' if l[0] == 'K' else 'Polymarket'} {l[1]} {l[2]}"


def look(kind, key, group):
    """One comparison, if Polymarket's copy is fresh. Returns seconds until the next useful look."""
    slug = next(i for v, i in group if v == "P"); jobs = {("K", i): pool.submit(kalshi_book, i) for v, i in group if v == "K"}; pb, age, left = poly_book(slug); books = {k: j.result() for k, j in jobs.items()}; books["P", slug] = pb
    d = S["days"].setdefault(iso(time.time())[:10], {}).setdefault(kind, dict(looks=0, too_old=0, over_1c=0, over_0c=0, best=-9))
    if pb["yes"] and pb["no"]: price_of[kind, key] = (pb["yes"][0][0] + 1 - pb["no"][0][0]) / 2
    if age > FRESH: d["too_old"] += 1; return left + 0.3
    x = best_pair(group, books)
    if not x: return 30
    e, a, b = x; d["looks"] += 1; d["over_1c"] += e >= MIN_EDGE; d["over_0c"] += e >= 0; d["best"] = round(max(d["best"], e), 4); now = time.time()
    if e >= MIN_EDGE and now - last_gap.get((kind, key), 0) > AGAIN:
        usd, gain = walk(a, b, books); time.sleep(2); books.update({("K", i): kalshi_book(i) for v, i in group if v == "K"}); u2, g2 = walk(a, b, books); last_gap[kind, key] = now
        r = dict(zip(FIELDS, (iso(now), kind, str(key[0]), ident(a), ident(b), round(1 - e, 4), round(e, 4), usd, gain, u2, g2, age, round((key[1] - now) / 60, 1), "")));
        S["rows"].append(r); log(f"gap: {r['leg1']} + {r['leg2']}, {e * 100:.1f}c after fees, ${usd:.0f} there, ${u2:.0f} two seconds later")
    return left + 0.3


def paid():
    """After the result: did the pair really pay $1 or more? This is what would catch two markets that only LOOK the same."""
    for r in S["rows"][-400:]:
        if r["paid"] != "" or time.time() < stamp(r["seen"]) + float(r["minutes_left"]) * 60 + (1200 if r["kind"] == "coins" else 5 * 3600): continue
        if time.time() > stamp(r["seen"]) + 4 * 86400: r["paid"] = "unknown"; continue
        tot = 0.0
        for leg in (r["leg1"], r["leg2"]):
            v, i, side = leg.split(" ")
            if v == "Kalshi": m = kal(f"/markets/{i}").get("market") or {}; x = {"yes": 1.0, "no": 0.0}.get(m.get("result"))
            else: x = num(((pol(f"/markets/{i}/bbo").get("marketData") or {}).get("settlementPx") or {}).get("value"))
            if x is None: tot = None; break
            tot += x if side == "yes" else 1 - x
        if tot is not None: r["paid"] = round(tot, 4)
        time.sleep(0.1)


def report(now, watching, left):
    R = S["rows"]; first = min(S["days"], default=""); full = max((dt.date.fromisoformat(iso(now)[:10]) - dt.date.fromisoformat(first)).days - 1, 0) if first else 0
    by = collections.defaultdict(list); [by[r["seen"][:10]].append(r) for r in R]; money = lambda x: sum(float(r["profit_after_2s"] or 0) for r in x); known = [r for r in R if r["paid"] not in ("", "unknown")]
    L = ["# Kalshi against Polymarket US: price gaps", "", f"Last good check {iso(now)}. Watching only: no bets, fake or real. Same questions found right now: {watching['coins']} coin, {watching['games']} games." + (f" Games left out because the names didn't match for sure: {left}." if left else ""), "",
         "| Day (UTC) | Fresh looks | Gaps of 1c+ | Most we could have made | Closest, coins | Closest, games |", "|---|---|---|---|---|---|"]
    for d in sorted(S["days"])[-15:]:
        x = S["days"][d]; c = lambda k: f"{x[k]['best'] * 100:+.1f}c" if k in x and x[k]["looks"] else "--"; L.append(f"| {d} | {sum(v['looks'] for v in x.values()):,} | {len(by[d])} | ${money(by[d]):,.2f} | {c('coins')} | {c('games')} |")
    L += ["", "\"Closest\" is what the best pair left per contract after both fees; below zero means the prices never disagreed enough.",
          f"Pairs that have settled: {len(known)}; paid less than $1: {sum(float(r['paid']) < 0.995 for r in known)}. (Should be 0. Anything else means the two markets were not the same question.)", "",
          "The money column is an upper limit: up to $200 a gap, with Kalshi's prices read again 2 seconds later, but Polymarket's could not be (its free feed renews every 30 seconds).", "",
          f"Rule set before the first look: judge once after 14 full days ({full} so far). Go on only if the money column averages $17 a day or more and 10 of the 14 days had some. Otherwise stop."]
    N.write_safely(F("gap_summary.md"), "\n".join(L) + "\n"); b = io.StringIO(newline=""); w = csv.DictWriter(b, FIELDS); w.writeheader(); w.writerows(R); N.write_safely(F("gaps.csv"), b.getvalue()); N.write_safely(F("gap_state.json"), json.dumps(S))
    N.write_safely(F("live.json"), json.dumps(dict(time=time.time(), gaps=len(R), profit=money(R), looks=sum(v["looks"] for x in S["days"].values() for v in x.values()), watching=sum(watching.values()))))


def git(*a): return subprocess.run(["git", "-C", DATA, *a], capture_output=True, text=True, timeout=90, env=dict(os.environ, GIT_TERMINAL_PROMPT="0"))


def backup():
    try:
        git("add", "--", "gaps.csv", "gap_summary.md")
        if git("diff", "--cached", "--quiet").returncode: git("commit", "-qm", "Gap watcher results [skip ci]")
        r = git("push", "-q", "origin", f"HEAD:refs/heads/{BRANCH}"); log("backed up to GitHub" if not r.returncode else "backup: push failed, will retry: " + r.stderr.strip()[-200:])
    except (OSError, subprocess.SubprocessError) as ex: log("backup failed, will retry:", ex)


def main(seconds=None):
    global S
    try: os.nice(10)                                                 # the coin bots go first
    except OSError: pass
    os.makedirs(DATA, exist_ok=True)
    if os.path.exists(F("gap_state.json")): S = json.load(open(F("gap_state.json")))
    log(f"gap watcher started: {len(S['rows'])} gaps on file. WATCHING ONLY."); due = collections.defaultdict(float); C, G, games, left, t0, n = {}, {}, {}, 0, time.monotonic(), 0; good = time.time()
    while seconds is None or time.monotonic() - t0 < seconds:
        a = time.monotonic(); now = time.time()
        def step(name, every, job, retry=60):
            if a < due[name]: return
            due[name] = a + retry
            try: job(); due[name] = a + every
            except Slow as ex:
                if "waiting" not in str(ex): log(f"{name}: slow, will retry:", ex)
            except Exception: log(f"{name} failed, will retry:\n" + traceback.format_exc())
            N.still_alive()
        def coins(): nonlocal C; C = coin_groups(now)
        def listing(): nonlocal games; games = poly_games(now); due["games"] = 0
        def match(): nonlocal G, left; G, left = game_groups(now, games)
        busy = now % 900 < 20 or now % 900 > 895                      # quarter hours: every coin bot asks Kalshi for its new market then
        if not busy:
            def lists():
                if kalshi_lists(now): due["coins"] = min(due["coins"], a + 10); due["games"] = min(due["games"], a + 60)
            step("Kalshi lists", 4, lists, 4); step("coins", 120, coins, 30); step("listing", 7200, listing, 300); step("games", 900, match)
        want = {("coins", k): v for k, v in C.items() if k[1] > now + 5 and 0.04 <= price_of.get(("coins", k), 0.5) <= 0.96}
        want.update({("games", k): v for k, v in G.items() if now - 4.5 * 3600 < k[1] < now + 3 * 3600 and 0.02 <= price_of.get(("games", k), 0.5) <= 0.98})
        ready = sorted((due_at.get(w, 0), w) for w in want if due_at.get(w, 0) <= now)
        try:
            for _, w in [] if busy else ready[:1]: due_at[w] = now + 30; due_at[w] = time.time() + look(*w, want[w]) + (30 if w[0] == "games" else 0); n += 1; good = time.time()
        except Slow as ex:
            if "404" not in str(ex) and "waiting" not in str(ex): log("slow or unreachable, carrying on:", ex); time.sleep(3)      # 404: a new window that Polymarket has not opened yet
        except Exception: log("look failed, carrying on:\n" + traceback.format_exc()); time.sleep(3)
        step("paid", 600, paid); step("report", 60, lambda: report(good, dict(coins=len(C), games=len(G)), left))
        if a >= due["log"]:
            log(f"check ok: {n} looks, {len(want)} questions being watched ({len(C)} coin and {len(G)} games found), {len(S['rows'])} gaps so far"); n = 0; due["log"] = a + 600
            for x in [x for x in due_at if x[1][1] < now - 6 * 3600]: due_at.pop(x, None); price_of.pop(x, None); last_gap.pop(x, None)
        if os.environ.get("BOT_BACKUP") == "1": step("backup", 1800, backup, 300)
        N.still_alive(); time.sleep(max(0.05, 1 - (time.monotonic() - a)))      # at most one look a second
    report(good, dict(coins=len(C), games=len(G)), left)
    return C, G, games


if __name__ == "__main__": main()
