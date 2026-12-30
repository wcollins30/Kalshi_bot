"""PAPER bot: buy "rain" the moment the official station reports it. Public data only, no key, no code that can place an order.

Why: on past days (rainfell/out/report.md) a station report of 0.01 inch or more was right 99.8% of the time, and "rain" was still sometimes for sale at 97c
or less at the report's own time stamp (87 times in 4.5 months), but mostly gone five minutes later (25 times). GitHub was too slow to try. This server is not.
What nobody knows yet: reports reach the public a few minutes after their time stamp. That is what this measures.

Rule, set Dec 30, 2026 before the first bet: every 15 seconds read the newest airport reports (aviationweather.gov) for the KXRAIN cities. At the first report of
the climate day (midnight to midnight standard time, first hour skipped because it can hold the day before's rain) with 0.01 inch or more in its hourly total,
buy YES if the ask is 97c or less, $10, only if that many contracts are offered and still offered a second later. One bet per market, held to the result.
Four cities Kalshi added since that test (Charlotte, Kansas City, Napa, Salt Lake City) are included. Kalshi settles on the same station, as published by The Weather Company.
Reports that arrived over 3 minutes before we saw them (after a restart) are skipped.
Verdict, once: at 60 settled bets, or on June 30, 2027 if that comes first. Keep only with a profit after fees and t of 2 or better by day. Under 20 bets by then
means the chance is too rare to matter: drop it. No changes to the rule before that."""
import csv, datetime as dt, io, json, os, re, subprocess, sys, time, traceback, urllib.request
import norain_bot as N

DATA = os.environ.get("BOT_DATA", "/tmp/rainfast-data"); BRANCH = os.environ.get("BOT_BRANCH", "rainfast-data"); utc = dt.timezone.utc
MAX_ASK, STAKE, LOOK, LATE = 0.97, 10, 15, 180; F = lambda n: os.path.join(DATA, n)
CODES = dict(CHI="ORD", DAL="DFW", DC="DCA", LV="LAS", MIN="MSP", NOLA="MSY", ORL="MCO", PHIL="PHL", SATX="SAT", WPB="DJT", NAPA="APC")   # city code -> station, where they differ
STD = {**dict.fromkeys("ATL BOS CLE CLT CMH DC DTW EWR IND LEX MIA NYC ORL PHIL PIT PVD SDF TPA TTN WPB".split(), -5), **dict.fromkeys("AUS CHI CLL DAL HOU MCI MIN MKE NOLA OKC SATX SGF STL".split(), -6),
       **dict.fromkeys("ABQ DEN PHX SLC".split(), -7), **dict.fromkeys("LAX LV NAPA SAN SEA SFO".split(), -8)}
STATION = {c: "K" + CODES.get(c, c) for c in STD}
FIELDS = ["seen", "ticker", "city", "report_time", "received", "report_age_s", "arrival_age_s", "inches", "bid", "ask", "offered", "ask_after_1s", "action", "contracts", "fee", "cost", "status", "result", "pnl", "settled", "raw"]
log = N.log; iso = lambda t: dt.datetime.fromtimestamp(t, utc).isoformat(timespec="seconds"); stamp = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()


def reports():
    """[(station, observed, received, inches, text)] from the last two hours. inches is None if the report has no hourly total."""
    url = "https://aviationweather.gov/api/data/metar?format=json&hours=2&ids=" + ",".join(sorted(STATION.values()))
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "kalshi-paper-bot/rainfast (github.com/wcollins30/Kalshi_bot)"}), timeout=15) as r: x = json.load(r)
    out = []
    for q in x or []:
        raw = q.get("rawOb") or ""; m = re.search(r"\sRMK\b.*?\sP(\d{4})(?=\s|$)", raw); got = q.get("receiptTime")
        if q.get("icaoId") and q.get("obsTime"): out.append((q["icaoId"], float(q["obsTime"]), stamp(got) if got else float(q["obsTime"]), int(m.group(1)) / 100 if m else None, raw))
    return sorted(out, key=lambda q: q[1])


def day_start(ticker):
    """(city, start of the climate day) for KXRAIN-26DEC30-NYC, or None."""
    m = re.match(r"KXRAIN-(\d\d[A-Z]{3}\d\d)-([A-Z]+)$", ticker)
    if not m or m.group(2) not in STD: return None
    return m.group(2), dt.datetime.strptime(m.group(1).title(), "%y%b%d").replace(tzinfo=utc).timestamp() - STD[m.group(2)] * 3600


def first_rain(rows, city, start):
    for s, t, got, inches, raw in rows:
        if s == STATION[city] and start + 3600 <= t < start + 86400 and inches and inches >= 0.01: return t, got, inches, raw


def book(ticker):
    ob = N.get(f"/markets/{ticker}/orderbook", {"depth": 10}) or {}; ob = ob.get("orderbook_fp") or ob.get("orderbook") or {}; y, n = N.bids(ob, "yes"), N.bids(ob, "no")
    return (y[0][0] if y else 0.0), (round(1 - n[0][0], 4) if n else 1.0), (n[0][1] if n else 0.0)


def load():
    if not os.path.exists(F("rainfast.csv")): return []
    with open(F("rainfast.csv"), newline="") as fh: return list(csv.DictReader(fh))


def save(rows):
    b = io.StringIO(newline=""); w = csv.DictWriter(b, FIELDS); w.writeheader(); w.writerows(rows); N.write_safely(F("rainfast.csv"), b.getvalue())


def look(rows, open_markets, obs):
    have = {r["ticker"] for r in rows}; new = 0
    for tk in open_markets:
        d = day_start(tk)
        if tk in have or not d: continue
        hit = first_rain(obs, *d)
        if not hit: continue
        t, got, inches, raw = hit; now = time.time(); r = dict.fromkeys(FIELDS, ""); r.update(seen=iso(now), ticker=tk, city=d[0], report_time=iso(t), received=iso(got), report_age_s=round(now - t), arrival_age_s=round(now - got), inches=inches, raw=raw[:160], status="signal")
        if now - got > LATE: r["action"] = "skipped: we saw it late"
        else:
            bid, ask, size = book(tk); r.update(bid=bid, ask=ask, offered=size); n = N.contracts_for(STAKE, ask) if ask > 0 else 0
            if ask > MAX_ASK + 1e-9 or ask <= 0: r["action"] = "too late: price already up"
            elif size < n: r["action"] = "too few offered"
            else:
                time.sleep(1); _, a2, s2 = book(tk); r["ask_after_1s"] = a2
                if a2 > ask + 1e-9 or s2 < n: r["action"] = "missed: gone a second later"
                else: fee = N.taker_fee(n, ask); r.update(action="bet", contracts=n, fee=fee, cost=round(n * ask + fee, 2), status="open")
        rows.append(r); have.add(tk); save(rows); new += 1; log(f"rain reported: {tk} {inches} in, report {r['report_age_s']}s old, arrived {r['arrival_age_s']}s ago, ask {r['ask']}, {r['action']}")
    return new


def settle(rows):
    n = 0
    for r in rows:
        if r["result"] or time.time() - stamp(r["seen"]) < 3 * 3600: continue
        m = (N.get(f"/markets/{r['ticker']}") or {}).get("market") or {}; time.sleep(0.1)
        if m.get("result") not in ("yes", "no"): continue
        r.update(result=m["result"], settled=iso(time.time())); n += 1
        if r["status"] == "open": r.update(status="settled", pnl=N.profit(int(r["contracts"]), float(r["ask"]), float(r["fee"]), m["result"] == "yes")); log(f"settled {r['ticker']} {'WON' if m['result'] == 'yes' else 'LOST'} ${r['pnl']}")
    if n: save(rows)
    return n


def report(rows, ok):
    on_time = [r for r in rows if not r["action"].startswith("skipped")]; done = [r for r in rows if r["status"] == "settled"]; pnl = sum(float(r["pnl"]) for r in done); med = lambda k: (sorted(float(r[k]) for r in on_time) or [0])[len(on_time) // 2]; c = {}
    for r in rows: c[r["action"]] = c.get(r["action"], 0) + 1
    res = [r for r in rows if r["result"]]
    L = ["# Rain the moment it's reported: PAPER results", "", f"Last good check {ok}. Fake money, live prices, $10 a bet, fees included.", "", "| | |", "|---|---|", f"| Stations that reported rain | {len(rows)} |", *(f"| {k} | {v} |" for k, v in sorted(c.items())),
         f"| Settled bets | {len(done)}, {sum(r['result'] == 'yes' for r in done)} won |", f"| Profit | ${pnl:,.2f} |", f"| Report right so far | {sum(r['result'] == 'yes' for r in res)} of {len(res)} |", "",
         f"Usual delay from the report's time stamp to us: {med('report_age_s') / 60:.1f} minutes, of which our own part (after it was published): {med('arrival_age_s'):.0f} seconds." if on_time else "No rain reported in time yet.", "",
         "Verdict once, at 60 settled bets or on June 30, 2027: keep only with a profit after fees and t of 2 or better by day. Under 20 bets by then: drop it, too rare."]
    N.write_safely(F("rainfast_summary.md"), "\n".join(L) + "\n"); N.write_safely(F("live.json"), json.dumps(dict(time=time.time(), profit=pnl, bets=len(done), signals=len(rows))))


def git(*a): return subprocess.run(["git", "-C", DATA, *a], capture_output=True, text=True, timeout=90, env=dict(os.environ, GIT_TERMINAL_PROMPT="0"))


def backup(files):
    try:
        git("add", "--", *files)
        if git("diff", "--cached", "--quiet").returncode: git("commit", "-qm", "Paper results [skip ci]")
        r = git("push", "-q", "origin", f"HEAD:refs/heads/{BRANCH}"); log("backed up to GitHub" if not r.returncode else "backup: push failed, will retry: " + r.stderr.strip()[-200:])
    except (OSError, subprocess.SubprocessError) as ex: log("backup failed, will retry:", ex)


def main():
    os.makedirs(DATA, exist_ok=True); rows = load(); save(rows); log(f"rain-now paper bot started: {len(rows)} reports on file. PAPER ONLY."); t_list = t_settle = t_back = t_log = 0.0; tickers = []; ok = "never"
    while True:
        a = time.monotonic()
        try:
            if a >= t_list: tickers = [m["ticker"] for m in N.rain_markets()]; t_list = a + 600
            obs = reports(); new = look(rows, tickers, obs); ok = iso(time.time())
            if a >= t_settle: new += settle(rows); t_settle = a + 900
            report(rows, ok)
            if a >= t_log: log(f"check ok: {len(obs)} reports from {len({o[0] for o in obs})} stations, {len(tickers)} rain markets open"); t_log = a + 600
        except N.ApiDown as ex: log("Kalshi unreachable, trying again:", ex)
        except (OSError, ValueError) as ex: log("weather reports unreachable, trying again:", type(ex).__name__, ex)
        except Exception: log("check failed, trying again:\n" + traceback.format_exc())
        if "once" in sys.argv: return
        if os.environ.get("BOT_BACKUP") == "1" and a >= t_back: backup(["rainfast.csv", "rainfast_summary.md"]); t_back = a + 1800
        N.still_alive(); time.sleep(max(3, LOOK - (time.monotonic() - a)))


if __name__ == "__main__": main()
