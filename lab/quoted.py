"""Two patterns from the wallet study, each tested once. Past data only. No bets, no effect on any bot. Will asked for these on Dec 30, 2026.

Everything below was fixed before any of this data was pulled.
A. DID IT REPEAT? The 12 wallets on Dec 15-28, the days held back from the study. Only these two numbers are looked at:
     late favorites   their buys at 95-100c (Dec 1-14: +2.4%, t 8.1)
     iii252           its esports trades, and what a matched pair cost (Dec 1-14: +1.7%, 97.2c)
   "Repeated" = a profit with t >= 2.5 counted by market. This alone earns nothing: that exchange is closed to US traders.
B. LATE FAVORITES ON KALSHI. Dec 1-28, up to 250 random games each from 11 sports and esports series. The first minute in a game's last 12 hours
   when a side's asking price is 95-98c with a gap of 2c or less, buy $10 of it at the NEXT minute's asking price if that is 99c or less, pay the taker fee,
   hold to the result. One bet a game. PASS = 300+ bets and a profit with t >= 2.5 by day.
C. BOTH SIDES OF ESPORTS ON KALSHI. Nov 18 - Dec 28, every settled CS2, LoL, Valorant and Dota 2 match (the busier side's market). Each minute,
   fair price = halfway between the last price a buyer paid and the last price a seller got, both in the last 5 minutes. If it is 10-90c, post offers of
   10 contracts 2c under fair on both sides (so a pair costs about 96c). Stop adding to a side once it is 30 contracts ahead. No fee on waiting offers in these series (checked in the run; charged if there is one). Hold to the result.
   Filled only if somebody trades at a WORSE price than ours within that minute. "Easy" also counts trades at our price, for information.
   PASS = 200+ matches with a fill and a profit with t >= 2.5 by day, on strict fills.
No second versions with other prices, gaps or hours. A pass earns a paper bot, nothing more. Seven or so ideas were tested this week, hence 2.5 and not 2.
Usage: python lab/quoted.py check | score"""
import datetime as dt, math, os, random, sys, time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "..", "backtest"), os.path.join(H, "..", "scanner")]
import patient as P, rain_learner as R, wallets as W
OUT = os.path.join(H, "out", "quoted.md"); utc = dt.timezone.utc
GAMES = ["KXNBAGAME", "KXNCAAMBGAME", "KXNFLGAME", "KXNCAAFGAME", "KXNHLGAME", "KXATPMATCH", "KXWTAMATCH"]; ESPORTS = ["KXCS2GAME", "KXLOLGAME", "KXVALORANTGAME", "KXDOTA2GAME"]
stamp = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp(); HEAD = ["| | Bets | Won | Average price | Profit | t by day |", "|---|---|---|---|---|---|"]


def settled(series, first, last):
    """{event: [markets]} that closed between two days with a clean result."""
    import weather_backtest as wb
    a, z = (int(dt.datetime.combine(d, dt.time(0), utc).timestamp()) for d in (first, last + dt.timedelta(days=1))); ev = defaultdict(list)
    for m in wb.list_settled_markets(series, {"min_close_ts": a, "max_close_ts": z}):
        if m.get("close_time") and a <= stamp(m["close_time"]) < z: ev[m["event_ticker"]].append(m)
    return {e: ms for e, ms in ev.items() if all(m.get("result") in ("yes", "no") for m in ms)}


# ---------- B
def asks(m):
    """[(minute, bid, ask)] for the last 12 hours, or None if the download failed."""
    z = int(stamp(m["close_time"])); s = m["ticker"].split("-")[0]; q = {"start_ts": z - 43200, "end_ts": z, "period_interval": 1}
    for path in (f"/series/{s}/markets/{m['ticker']}/candlesticks", f"/historical/markets/{m['ticker']}/candlesticks"):
        r = P.api(path, q)
        if r is None: continue
        out = []
        for c in r.get("candlesticks") or []:
            b, a = ((c.get(k) or {}) for k in ("yes_bid", "yes_ask")); b, a = (x.get("close_dollars", x.get("close")) for x in (b, a))
            if b is not None and a is not None: out.append((c["end_period_ts"], *(float(v) / (100 if isinstance(v, int) else 1) for v in (b, a))))
        if out: return sorted(out)
    return None


def late(ms, curves):
    """The one bet for this game: (day, profit, cost, won, price) or None."""
    best = None
    for m, q in zip(ms, curves):
        for (t, b, a), nxt in zip(q or [], (q or [])[1:]):
            if 0.95 - 1e-9 <= a <= 0.98 + 1e-9 and a - b <= 0.02 + 1e-9:
                if nxt[2] <= 0.99 + 1e-9 and nxt[2] > 0 and (best is None or t < best[0]): best = (t, m, nxt[2])
                break
    if not best: return None
    t, m, p = best; n = max(int(10 / p), 1); f = R.fee(n, p); won = m["result"] == "yes"
    return dt.datetime.fromtimestamp(t, utc).date().isoformat(), n * won - n * p - f, n * p + f, won, p


# ---------- C
def quote_both(ts, won_yes, rate, strict=True):
    """Runs the two offers through one match's trades. ts: [(seconds, yes price, taker side)]. Returns (profit, dollars, pairs, pair cost, fills)."""
    yes = no = cash = fees = 0.0; paid = [0.0, 0.0]; fills = 0; i = 0; eps = 1e-9
    if not ts: return None
    t = ts[0][0] + 60; last = {}
    while t < ts[-1][0]:
        while i < len(ts) and ts[i][0] <= t: last[ts[i][2]] = ts[i]; i += 1
        fair = (last["yes"][1] + last["no"][1]) / 2 if len(last) == 2 and t - min(x[0] for x in last.values()) <= 300 else 0
        if 0.10 - eps <= fair <= 0.90 + eps:
            by, bn = math.floor((fair - 0.02) * 100 + 1e-6) / 100, math.floor((1 - fair - 0.02) * 100 + 1e-6) / 100; j = i; gy = gn = False
            while j < len(ts) and ts[j][0] <= t + 60:
                _, p, side = ts[j]; j += 1
                gy |= side == "no" and (p < by - eps if strict else p <= by + eps); gn |= side == "yes" and (p > 1 - bn + eps if strict else p >= 1 - bn - eps)
            for hit, price, k in ((gy and yes - no < 30, by, 0), (gn and no - yes < 30, bn, 1)):
                if hit:
                    yes, no = yes + 10 * (k == 0), no + 10 * (k == 1); paid[k] += 10 * price; cash -= 10 * price; fees += math.ceil(rate * 10 * price * (1 - price) * 100 - eps) / 100; fills += 1
        t += 60
    if not fills: return None
    return cash - fees + (yes if won_yes else no), sum(paid) + fees, min(yes, no), (paid[0] / yes + paid[1] / no) if yes and no else None, fills


def rate(series):
    s = (P.api(f"/series/{series}", {}) or {}).get("series") or {}; k = str(s.get("fee_type"))
    if k == "None": raise SystemExit(f"could not read the fee setting for {series}")
    return 0.0175 * float(s.get("fee_multiplier") or 1) if "maker" in k else 0.0


def esport(m):
    z = int(stamp(m["close_time"])); x = P.trades(m["ticker"], z - 43200, z); return None if x is None else [(stamp(t), p, side) for t, p, _, side in x]


def part_b(L):
    jobs = []; r = random.Random(30)
    for s in GAMES + ESPORTS: ev = sorted(settled(s, dt.date(2026, 12, 1), dt.date(2026, 12, 28)).items()); r.shuffle(ev); jobs += [(s, ms) for _, ms in ev[:250]]; print(s, len(ev), "games", flush=True)
    with ThreadPoolExecutor(4) as ex: curves = list(ex.map(lambda j: [asks(m) for m in j[1]], jobs))
    bad = sum(all(q is None for q in c) for c in curves); bets = [(s, late(ms, c)) for (s, ms), c in zip(jobs, curves)]; bets = [(s, b) for s, b in bets if b]
    if bad > 0.1 * len(jobs): L += ["## B. Late favorites on Kalshi", "", f"NO VERDICT: {bad} of {len(jobs)} games failed to download.", ""]; return
    x = R.line("**all games (the test)**", [b for _, b in bets]); ok = len(bets) >= 300 and x[1] > 0 and x[3] >= 2.5
    L += ["## B. Late favorites on Kalshi", "", f"**Verdict: {'PASS' if ok else 'NOT PASSED, drop it'}.** {len(jobs)} games looked at, {bad} without prices.", ""] + HEAD + [x[0]] + [R.line(s, [b for k, b in bets if k == s])[0] for s in GAMES + ESPORTS] + [""]


def part_c(L):
    jobs = []
    for s in ESPORTS:
        k = rate(s); ev = settled(s, dt.date(2026, 11, 18), dt.date(2026, 12, 28)); print(s, len(ev), "matches, waiting fee", k, flush=True); jobs += [(s, k, max(ms, key=lambda m: float(m.get("volume_fp") or m.get("volume") or 0))) for ms in ev.values()]
    with ThreadPoolExecutor(4) as ex: tr = list(ex.map(lambda j: esport(j[2]), jobs))
    bad = sum(x is None for x in tr); L += ["## C. Both sides of esports on Kalshi", ""]
    if bad > 0.05 * len(jobs): L += [f"NO VERDICT: {bad} of {len(jobs)} matches failed to download.", ""]; return
    rows = {}
    for strict in (True, False): rows[strict] = [(s, m["close_time"][:10], q) for (s, k, m), x in zip(jobs, tr) if x for q in [quote_both(x, m["result"] == "yes", k, strict)] if q]
    def line(name, xs):
        if not xs: return f"| {name} | 0 | | | | | |", 0, 0
        p, u = sum(q[0] for _, _, q in xs), sum(q[1] for _, _, q in xs); n = sum(q[2] for _, _, q in xs); c = sum(q[2] * q[3] for _, _, q in xs if q[3]) / n if n else float("nan"); t = R.t_day([d for _, d, _ in xs], [q[0] for _, _, q in xs])
        return f"| {name} | {len(xs)} | {sum(q[4] for _, _, q in xs):,} | {'-' if p < 0 else '+'}${abs(p):,.2f} ({100 * p / u:+.1f}%) | {t:+.1f} | {100 * c:.1f}c | {200 * n / max(sum(q[4] * 10 for _, _, q in xs), 1):.0f}% |", p, t
    x = line("**strict fills (the test)**", rows[True]); ok = len(rows[True]) >= 200 and x[1] > 0 and x[2] >= 2.5
    L += [f"**Verdict: {'PASS' if ok else 'NOT PASSED, drop it'}.** {len(jobs)} matches, {bad} failed to download.", "", "| | Matches | Fills | Profit | t by day | Pair cost | Shares in pairs |", "|---|---|---|---|---|---|---|", x[0], line("easy fills", rows[False])[0]] + [line(f"{s}, strict", [r for r in rows[True] if r[0] == s])[0] for s in ESPORTS] + [""]


def part_a(L):
    a, z = (int(dt.datetime(2026, 12, d, tzinfo=utc).timestamp()) for d in (15, 29)); jobs = []
    for w, (n, _) in W.C.WALLETS.items():
        for d in range(a, z, 86400): jobs += [(w, d + h * 3600, d + h * 3600 + 3599) for h in (2, 8, 14, 20)] if n in W.FAST else [(w, d, d + 86399)]
    def safe(j):
        try: return W.trades(j)
        except W.C.Slow: return None
    with ThreadPoolExecutor(4) as ex: got = list(ex.map(safe, jobs))
    bad = sum(g is None for g in got); T = W.value([t for g in got for t in g or [] if (t["buy"] and t["p"] >= 0.95) or (t["w"] == "iii252" and t["kind"] == "esports")])
    lf, ii = [t for t in T if t["buy"] and t["p"] >= 0.95], [t for t in T if t["w"] == "iii252" and t["kind"] == "esports"]; b, c, sh = W.pairs(ii) if ii else (0, None, 0)
    say = lambda xs: "nothing to look at" if not xs else "REPEATED" if W.stat(xs)[1] > 0 and W.stat(xs)[3] >= 2.5 else "did NOT repeat"
    L += ["## A. Did it repeat for the wallets? (Dec 15-28)", ""] + W.table("What", [("buys at 95-100c, all wallets", lf), ("iii252, esports", ii)])[:-1] + ["", f"Late favorites: **{say(lf)}**. iii252: **{say(ii)}**; bought both sides in {b:.0f}% of matches, pair cost {'--' if c is None else f'{100 * c:.1f}c'}, {sh:.0f}% of shares in pairs. {bad} of {len(jobs)} parts failed.", ""]
    L += W.table("Late favorites by wallet", sorted(W.group(lf, lambda t: t["w"]).items()))


def check():
    ev = settled("KXCS2GAME", dt.date(2026, 11, 20), dt.date(2026, 12, 28)); print(len(ev), "CS2 matches; fee", rate("KXCS2GAME")); xs = sorted(ev.items()); ok = 0
    for e, ms in (xs[0], xs[len(xs) // 2], xs[-1]):
        q, x = asks(ms[0]), esport(ms[0]); print(e, "prices", None if q is None else len(q), (q or [None])[-1], "| trades", None if x is None else len(x), (x or [None])[-1]); ok += bool(q) and bool(x)
    g = settled("KXNBAGAME", dt.date(2026, 12, 1), dt.date(2026, 12, 28)); print(len(g), "NBA games"); q = asks(next(iter(g.values()))[0]); print("NBA prices", None if q is None else len(q))
    if ok < 2 or not q or len(ev) < 50: raise SystemExit("CHECK FAILED")
    print("CHECK OK")


def score():
    if os.path.exists(OUT): print("Already scored. This test runs once."); return
    L = ["# Two patterns from the wallets, tested once", "", f"Run {dt.datetime.now(utc):%Y-%m-%d %H:%M} UTC. Fake money, after fees. Rules are at the top of lab/quoted.py.", ""]
    for part in (part_a, part_b, part_c):
        try: part(L)
        except Exception as ex: L += [f"{part.__name__} stopped with an error, no verdict: {type(ex).__name__}: {ex}", ""]
        print(f"{part.__name__} done", flush=True)
    text = "\n".join(L); open(OUT, "w").write(text); print(text)


if __name__ == "__main__": {"check": check, "score": score}[sys.argv[1]]()
