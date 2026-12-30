"""WATCHER, paper only: do Kalshi and Polymarket US ever sell the two sides of the same question for less than $1 together? Public data, no key, no orders.

What it compares (only pairs whose written rules match, read Dec 30, 2026):
  coins  every question about a coin's official CF Benchmarks price at one moment: Kalshi's 15-minute and hourly markets, Polymarket US's 15-minute, 1-hour and hourly ones.
         "At or above 48,600" costs at least as much as "at or above 48,700", so buying YES on the lower and NO on the higher always pays $1 or more.
  games  the winner of the same NBA, NHL, NFL and college game. Same rules, except that a game cancelled for good settles at each exchange's own "fair price".
Left out on purpose: temperatures (Kalshi settles on The Weather Company, Polymarket US on the National Weather Service) and esports (none live on Polymarket US).
A gap counts when both sides together, after both fees (Polymarket's year-end fee rebate ignored), leave 1c or more a contract, checked in both live order books.
Then it is re-read about once a second until it closes. Money figures use what was STILL there 2 seconds later, up to $200 a gap. After the result, it checks that the pair really paid $1.

Rule, set Dec 30, 2026 before the first look: judge once after 14 full days. Build a paper trader only if gaps with $50+ still there after 2 seconds came
at least 5 times a day on average, on at least 10 of the 14 days. Otherwise stop. No loosening of the marks."""
import collections, csv, datetime as dt, io, json, os, re, subprocess, sys, time, traceback, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
import norain_bot as N

DATA = os.environ.get("BOT_DATA", "/tmp/gap-data"); BRANCH = os.environ.get("BOT_BRANCH", "gap-data"); utc = dt.timezone.utc; P_BASE = "https://gateway.polymarket.us/v1"; F = lambda n: os.path.join(DATA, n)
K_BASE = N.BASES[0]; K_FEE, P_FEE, MIN_EDGE, MAX_USD, REAL_USD, FOLLOW = 0.07, 0.0695, 0.01, 200, 50, 300
COINS = ["BTC", "ETH", "SOL", "XRP", "DOGE", "BNB", "HYPE", "ZEC"]; HOURLY = ["BTC", "ETH", "SOL", "XRP"]; GAMES = dict(nba="KXNBAGAME", nhl="KXNHLGAME", nfl="KXNFLGAME", cfb="KXNCAAFGAME", cbb="KXNCAAMBGAME")
FIELDS = ["seen", "kind", "group", "leg1", "leg2", "price1", "price2", "best_edge", "usd_at_first", "profit_at_first", "usd_after_2s", "profit_after_2s", "lasted_s", "minutes_left", "paid", "status"]
log = N.log; iso = lambda t: dt.datetime.fromtimestamp(t, utc).isoformat(timespec="seconds"); stamp = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp(); pool = ThreadPoolExecutor(6)
num = lambda x: float(x) if x not in (None, "") else None


class Slow(Exception): pass


def http(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "kalshi-paper-bot/gap", "Accept": "application/json"}), timeout=8) as r: return json.load(r)
    except (OSError, ValueError) as ex: raise Slow(f"{url.split('?')[0][-60:]} {type(ex).__name__} {getattr(ex, 'code', '')}")


kal = lambda path, **p: http(K_BASE + path + "?" + urllib.parse.urlencode(p)); pol = lambda path, p=(): http(P_BASE + path + "?" + urllib.parse.urlencode(list(p)))
rule = lambda m: " ".join(str(m.get(k) or "") for k in ("rules_primary", "rules_secondary", "description"))
fee = lambda venue, p: (K_FEE if venue == "K" else P_FEE) * p * (1 - p)


# ---------------------------------------------------------------- what to compare.  One entry: (venue, id, meaning).  Coins: meaning = the level.  Games: "A" or "B".
def coin_groups(now):
    """{("BTC", end time): {(venue, id): level}}. A market is used only if its text names the CF Benchmarks index."""
    G = collections.defaultdict(dict); odd = 0
    for c in COINS:
        for m in kal("/markets", series_ticker=f"KX{c}15M", status="open", limit=20).get("markets") or []:
            z = stamp(m["close_time"])
            if m.get("floor_strike") and m.get("strike_type") == "greater_or_equal" and stamp(m["open_time"]) <= now < z and "CF Benchmarks" in rule(m): G[c, z][("K", m["ticker"])] = float(m["floor_strike"])
        time.sleep(0.15)
        if c in HOURLY:
            for m in kal("/markets", series_ticker=f"KX{c}D", status="open", min_close_ts=int(now), max_close_ts=int(now) + 3700, limit=1000).get("markets") or []:
                b, a = num(m.get("yes_bid_dollars")), num(m.get("yes_ask_dollars"))
                if m.get("strike_type") == "greater" and m.get("floor_strike") is not None and b is not None and a is not None and a >= 0.02 and b <= 0.98 and "CF Benchmarks" in rule(m):
                    s = str(m["floor_strike"]); step = 10 ** -len(s.split(".")[1]) if "." in s else 0; G[c, stamp(m["close_time"])][("K", m["ticker"])] = round(float(s) + step, 8)      # "above 48,499.99" is "at or above 48,500"
            time.sleep(0.15)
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
    return {k: v for k, v in G.items() if len({x[0] for x in v}) == 2}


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
        ev, cur = [], None
        for _ in range(4):
            r = kal("/events", series_ticker=series, status="open", with_nested_markets="true", limit=200, **({"cursor": cur} if cur else {})); ev += r.get("events") or []; cur = r.get("cursor"); time.sleep(0.15)
            if not cur: break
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
def quotes(ids):
    """{(venue, id): (yes bid, yes ask)} from the listings. All requests go out together so the two exchanges are read at the same moment."""
    k, p = [i for v, i in ids if v == "K"], [i for v, i in ids if v == "P"]; jobs = [pool.submit(kal, "/markets", tickers=",".join(k[i:i + 80]), limit=1000) for i in range(0, len(k), 80)]
    more = [pool.submit(pol, "/markets", [("limit", 100)] + [("slug", s) for s in p[i:i + 60]]) for i in range(0, len(p), 60)]; out = {}
    for j in jobs:
        for m in j.result().get("markets") or []:
            if m.get("status") in ("active", "open"): out["K", m["ticker"]] = (num(m.get("yes_bid_dollars")) or None, (num(m.get("yes_ask_dollars")) or None))
    for j in more:
        for m in j.result().get("markets") or []:
            if m.get("status") in (None, "MARKET_STATUS_OPEN"): out["P", m["slug"]] = (num((m.get("bestBidQuote") or {}).get("value")), num((m.get("bestAskQuote") or {}).get("value")))
    return {i: tuple(x if x and 0 < x < 1 else None for x in v) for i, v in out.items()}


def pairs(kind, group, Q):
    """Every YES + NO pair that must pay at least $1, as (edge after fees, leg, leg). A leg is (venue, id, "yes"/"no", price)."""
    ys, ns = [], []
    for (v, i), mean in group.items():
        b, a = Q.get((v, i), (None, None))
        if kind == "coins":
            if a: ys.append((mean, (v, i, "yes", a)))
            if b: ns.append((mean, (v, i, "no", round(1 - b, 6))))
        else:                                                        # YES on A, or NO on B, both mean "A wins"
            if a: (ys if mean == "A" else ns).append((0, (v, i, "yes", a)))
            if b: (ns if mean == "A" else ys).append((0, (v, i, "no", round(1 - b, 6))))
    out = [(1 - y[3] - n[3] - fee(y[0], y[3]) - fee(n[0], n[3]), y, n) for ly, y in ys for ln, n in ns if ly <= ln * (1 + 1e-12) and y[:2] != n[:2]]
    return sorted(out, key=lambda x: -x[0])


def asks(leg):
    """[(price, contracts)] on offer for this leg, cheapest first, from the live order book. Buying one side means taking the other side's bids."""
    v, i, side, _ = leg
    if v == "K":
        ob = kal(f"/markets/{i}/orderbook", depth=20); ob = ob.get("orderbook_fp") or ob.get("orderbook") or {}; return [(round(1 - p, 6), q) for p, q in N.bids(ob, "no" if side == "yes" else "yes")]
    d = pol(f"/markets/{i}/book").get("marketData") or {}
    if d.get("state") != "MARKET_STATE_OPEN": return []
    x = [(float(o["px"]["value"]), float(o["qty"])) for o in d.get("offers" if side == "yes" else "bids") or []]; return sorted((p if side == "yes" else round(1 - p, 6), q) for p, q in x)


def walk(l1, l2):
    """How much could be bought, up to $200, while each pair still leaves 1c after fees: (dollars, profit, best edge)."""
    a, b = (j.result() for j in [pool.submit(asks, l) for l in (l1, l2)]); a, b = [list(x) for x in a], [list(x) for x in b]; usd = gain = 0.0; best = None; i = j = 0
    while i < len(a) and j < len(b):
        p, q = a[i][0], b[j][0]; f = fee(l1[0], p) + fee(l2[0], q); e = 1 - p - q - f; best = e if best is None else best
        if e < MIN_EDGE - 1e-9: break
        n = min(a[i][1], b[j][1], (MAX_USD - usd) / (p + q + f)); usd += n * (p + q + f); gain += n * e; a[i][1] -= n; b[j][1] -= n
        if usd >= MAX_USD - 0.01: break
        i += a[i][1] <= 1e-9; j += b[j][1] <= 1e-9
    return round(usd, 2), round(gain, 2), best


# ---------------------------------------------------------------- the record
S = dict(rows=[], days={}, close={}); live = {}
ident = lambda l: f"{'Kalshi' if l[0] == 'K' else 'Polymarket'} {l[1]} {l[2]}"


def tally(kind, edge):
    d = S["days"].setdefault(iso(time.time())[:10], {}).setdefault(kind, dict(looks=0, over_1c=0, over_0c=0, within_1c=0, best=-9)); d["looks"] += 1; d["over_1c"] += edge >= MIN_EDGE; d["over_0c"] += edge >= 0; d["within_1c"] += edge >= -0.01; d["best"] = round(max(d["best"], edge), 4)


def check(kind, key, group, Q):
    ps = pairs(kind, group, Q)
    if not ps: return
    tally(kind, ps[0][0]); now = time.time()
    for e, y, n in ps[:3]:
        if e < MIN_EDGE - 1e-9: break
        g = (y[:3], n[:3])
        if g in live: continue
        usd, gain, best = walk(y, n)
        if usd <= 0: S["close"]["listing showed a gap, order books did not"] = S["close"].get("listing showed a gap, order books did not", 0) + 1; continue
        r = dict.fromkeys(FIELDS, ""); r.update(seen=iso(now), kind=kind, group=str(key[0]), leg1=ident(y), leg2=ident(n), price1=y[3], price2=n[3], best_edge=round(best, 4), usd_at_first=usd, profit_at_first=gain, minutes_left=round((key[1] - now) / 60, 1), status="open", lasted_s=0)
        live[g] = dict(r=r, t0=time.time(), last=time.time(), y=y, n=n, end=key[1]); S["rows"].append(r); log(f"gap: {r['leg1']} at {y[3]} + {r['leg2']} at {n[3]}, {best * 100:.1f}c after fees, ${usd:.0f} there")
        break


def follow():
    for g, o in list(live.items()):
        usd, gain, best = walk(o["y"], o["n"]); t = time.time(); r = o["r"]; age = t - o["t0"]
        if usd > 0: o["last"] = t; r["best_edge"] = round(max(r["best_edge"], best), 4)
        if r["usd_after_2s"] == "" and (age >= 2 or usd <= 0): r["usd_after_2s"], r["profit_after_2s"] = (usd, gain)
        r["lasted_s"] = round(o["last"] - o["t0"], 1)
        if usd <= 0 or age > FOLLOW: r["status"] = "ended" if usd <= 0 else "still open after 5 min"; o["done"] = True; del live[g]; log(f"gap over after {r['lasted_s']}s, ${r['usd_after_2s']} was there 2s in: {r['leg1']} + {r['leg2']}")


def paid():
    """After the result: did the pair really pay $1 or more? This is what would catch two markets that only LOOK the same."""
    for r in S["rows"][-400:]:
        if r["paid"] != "" or r["status"] == "open" or time.time() < stamp(r["seen"]) + float(r["minutes_left"]) * 60 + (1200 if r["kind"] == "coins" else 5 * 3600): continue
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
    R = S["rows"]; real = [r for r in R if r["usd_after_2s"] not in ("", None) and float(r["usd_after_2s"]) >= REAL_USD]; first = min(S["days"], default=""); full = max((dt.date.fromisoformat(iso(now)[:10]) - dt.date.fromisoformat(first)).days - 1, 0) if first else 0
    by = collections.defaultdict(list); [by[r["seen"][:10]].append(r) for r in R]; money = lambda x: sum(float(r["profit_after_2s"] or 0) for r in x); known = [r for r in R if r["paid"] not in ("", "unknown")]
    L = ["# Kalshi against Polymarket US: price gaps", "", f"Last good check {iso(now)}. Watching only: no bets, fake or real. Matched right now: {watching}." + (f" Games left out because the team names didn't match for sure: {left}." if left else ""), "",
         "| Day (UTC) | Gaps of 1c+ | $50+ still there 2s later | Profit if caught 2s later | Closest it came, coins | Closest it came, games |", "|---|---|---|---|---|---|"]
    for d in sorted(S["days"])[-15:]:
        x = S["days"][d]; c = lambda k: f"{x[k]['best'] * 100:+.1f}c" if k in x else "--"; L.append(f"| {d} | {len(by[d])} | {sum(r in real for r in by[d])} | ${money(by[d]):,.2f} | {c('coins')} | {c('games')} |")
    lasted = sorted(float(r["lasted_s"] or 0) for r in R)
    L += ["", f"All gaps: {len(R)}. Usual length: {lasted[len(lasted) // 2] if lasted else 0:.1f} seconds. Profit counts up to $200 a gap, after both fees.",
          f"Pairs that have settled: {len(known)}; paid less than $1: {sum(float(r['paid']) < 0.995 for r in known)}. (Should be 0. Anything else means the two markets were not the same question.)",
          *[f"{k[0].upper() + k[1:]}: {v} times." for k, v in S["close"].items()], "",
          "\"Closest\" is what the best pair left per contract after fees; below zero means no gap that day.", "",
          f"Rule set before the first look: judge once after 14 full days ({full} so far). Build a paper trader only if gaps with $50+ still there after 2 seconds came 5+ times a day on average, on at least 10 of the 14 days. Otherwise stop."]
    N.write_safely(F("gap_summary.md"), "\n".join(L) + "\n"); b = io.StringIO(newline=""); w = csv.DictWriter(b, FIELDS); w.writeheader(); w.writerows(R); N.write_safely(F("gaps.csv"), b.getvalue()); N.write_safely(F("gap_state.json"), json.dumps(S))
    N.write_safely(F("live.json"), json.dumps(dict(time=time.time(), gaps=len(R), real=len(real), profit=money(R), watching=sum(watching.values()))))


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
    if os.path.exists(F("gap_state.json")):
        S = json.load(open(F("gap_state.json")))
        for r in S["rows"]:
            if r["status"] == "open": r["status"] = "cut off by a restart"
    log(f"gap watcher started: {len(S['rows'])} gaps on file. WATCHING ONLY."); due = collections.defaultdict(float); C, G, games, left, t0, n = {}, {}, {}, 0, time.monotonic(), 0; good = time.time()
    while seconds is None or time.monotonic() - t0 < seconds:
        a = time.monotonic(); now = time.time()
        def step(name, every, job, retry=60):
            if a < due[name]: return
            due[name] = a + retry
            try: job(); due[name] = a + every
            except Slow as ex: log(f"{name}: slow, will retry:", ex)
            except Exception: log(f"{name} failed, will retry:\n" + traceback.format_exc())
            N.still_alive()
        def coins(): nonlocal C; C = coin_groups(now)
        def listing(): nonlocal games; games = poly_games(now); due["games"] = 0
        def match(): nonlocal G, left; G, left = game_groups(now, games)
        busy = now % 900 < 14 or now % 900 > 895                      # quarter hours: every coin bot asks Kalshi for its new market then
        if not busy: step("coins", 60 if any(z % 900 == 0 and z - now < 900 for _, z in C) and all(z > now for _, z in C) else 5, coins, 15); step("listing", 7200, listing, 300); step("games", 900, match)
        want = {("coins", k): v for k, v in C.items() if k[1] > now + 2}
        if a >= due["look at games"]: want.update({("games", k): v for k, v in G.items() if now - 4.5 * 3600 < k[1]}); due["look at games"] = a + 10
        try:
            if want and not busy:
                Q = quotes([i for v in want.values() for i in v])
                for (kind, key), group in want.items(): check(kind, key, group, Q)
                good = time.time(); n += 1
            if live: follow()
        except Slow as ex: log("slow or unreachable, carrying on:", ex); time.sleep(3)
        except Exception: log("look failed, carrying on:\n" + traceback.format_exc()); time.sleep(3)
        step("paid", 600, paid); watching = dict(coins=len(C), games=len(G))
        step("report", 60, lambda: report(good, watching, left))
        if a >= due["log"]: log(f"check ok: {n} looks, {len(C)} coin groups ({sum(map(len, C.values()))} markets), {len(G)} games, {len(S['rows'])} gaps so far"); n = 0; due["log"] = a + 300
        if os.environ.get("BOT_BACKUP") == "1": step("backup", 1800, backup, 300)
        N.still_alive(); time.sleep(max(0.2, (1.0 if live else 3.0) - (time.monotonic() - a)))
    report(good, dict(coins=len(C), games=len(G)), left)
    return C, G, games


if __name__ == "__main__": main()
