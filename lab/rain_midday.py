"""One-time test of a locked rule: the crowd overprices "rain" at midday. Past prices only. No bets, no effect on the bots.

Rule (locked Dec 23, 2026, found on Jul 15-Dec 3): 12 hours before a KXRAIN market closes, if "rain" is priced 50-70c (middle of bid and
ask, ends included) with a gap of 5c or less, buy "no rain" at the ask, $10, whole contracts, hold to the end.
There it made +$584 on 140 bets (81 won). That was picked from about 100 variations, so only new days count.
Test days: Dec 4-28, 2026, scored once. (Was Dec 4-30 on Thursday; Will asked for it tonight, Dec 29, so the end date moved to the last
settled day before any of these days were pulled. Nothing else changed.) Verdict, written Dec 29 before any of these days were pulled:
  PASS         a profit after fees even when paying 1 cent more. It earns a live PAPER rule, nothing more.
  NOT PASSED   anything else: drop it.
  TOO FEW      under 15 bets: no verdict; the days go on counting toward a later one.
A pass on about 25 bets is weak evidence, so t is printed too. The other price bands are information only.
Usage: python lab/rain_midday.py check   re-pulls Dec 1-3 (old data) and compares with the saved quotes. Scores nothing.
       python lab/rain_midday.py score   writes scanner/out/rain_midday_report.md once.
       python lab/rain_midday.py older   lists Kalshi's other rain series, for a later test on more days. Scores nothing."""
import csv, datetime as dt, glob, math, os, sys, time

H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, ".."); OUT = os.path.join(ROOT, "scanner", "out")
REPORT = os.path.join(OUT, "rain_midday_report.md"); FIRST, LAST = dt.date(2026, 12, 4), dt.date(2026, 12, 28)
OPENS = dt.datetime(2026, 12, 29, 14, tzinfo=dt.timezone.utc)


def fee(n, p): return math.ceil(0.07 * n * p * (1 - p) * 100 - 1e-9) / 100


def score(rows, lo=0.50, hi=0.70, worse=0.0):
    """[(day, profit, cost, won, price)] for the locked rule."""
    out = []
    for r in rows:
        if r["bid12"] in ("", None) or r["ask12"] in ("", None): continue
        b, a = float(r["bid12"]), float(r["ask12"]); mid = (a + b) / 2
        if b <= 0 or a - b > 0.05 + 1e-9 or not lo - 1e-9 <= mid <= hi + 1e-9: continue
        p = 1 - b + worse
        if p >= 1: continue
        n = int(10 / p + 1e-9); f = fee(n, p); win = r["result"] == "no"; out.append((r["day"], n * win - n * p - f, n * p + f, win, p))
    return out


def t_by_day(b):
    """t of the profit per bet, bets on one day counted together."""
    if len(b) < 6: return 0.0
    m = sum(x[1] for x in b) / len(b); by = {}
    for x in b: by[x[0]] = by.get(x[0], 0) + x[1] - m
    return m * len(b) / (math.sqrt(sum(v * v for v in by.values())) + 1e-9)


def money(x): return f"{'-' if x < 0 else '+'}${abs(x):,.2f}"


def line(name, b):
    if not b: return f"| {name} | 0 | | | | |"
    m = sum(x[1] for x in b); return f"| {name} | {len(b)} | {sum(x[3] for x in b)} | {100 * sum(x[4] for x in b) / len(b):.0f}c | {money(m)} ({100 * m / sum(x[2] for x in b):+.1f}%) | {t_by_day(b):+.1f} |"


def pull(first, last):
    """Settled KXRAIN markets for these days with the quote 12 hours before close, read the same way as rain_collect.py."""
    sys.path[:0] = [os.path.join(ROOT, "backtest"), os.path.join(ROOT, "gas"), os.path.join(ROOT, "scanner")]
    import weather_backtest as wb
    from collect import hourly_candles
    from rain_forecast import parse_ticker
    rows, failed = [], 0
    for m in sorted(wb.list_settled_markets("KXRAIN"), key=lambda m: m["ticker"]):
        p = parse_ticker(m["ticker"])
        if not p or not first <= p[1] <= last or m.get("result") not in ("yes", "no"): continue
        c, o = (int(dt.datetime.fromisoformat(m[k].replace("Z", "+00:00")).timestamp()) for k in ("close_time", "open_time"))
        cs = hourly_candles("KXRAIN", m["ticker"], max(o, c - 30 * 3600), c + 3600); time.sleep(0.05); failed += cs is None; ts = c - 12 * 3600
        q = [x for x in cs or [] if x[0] and x[0] <= ts and ts - x[0] <= 7200 and x[1] is not None and x[2] is not None]
        rows.append(dict(ticker=m["ticker"], city=p[0], day=p[1].isoformat(), result=m["result"], bid12=q[-1][1] if q else "", ask12=q[-1][2] if q else "", vol12=q[-1][4] if q else "",
                         hourly=" ".join(f"{round((c - x[0]) / 3600)}:{x[1]}:{x[2]}" for x in cs or [] if x[0] and x[0] < c and x[1] is not None and x[2] is not None)))
    return rows, failed


def saved(): return [r for f in sorted(glob.glob(os.path.join(OUT, "rain_quotes_*.csv"))) for r in csv.DictReader(open(f, newline=""))]


def check():
    """Proves the download works on days that are already known. Never touches the test days."""
    old = {r["ticker"]: r for r in saved()}; b = score(old.values()); print(line("Old data (expect 140 bets, 81 won, +$583.67)", b))
    if (len(b), sum(x[3] for x in b)) != (140, 81): raise SystemExit("the old result no longer reproduces")
    new, failed = pull(dt.date(2026, 12, 1), dt.date(2026, 12, 3)); f = lambda x: None if x in ("", None) else round(float(x), 4)
    both = [r for r in new if r["ticker"] in old]; same = sum((f(r["bid12"]), f(r["ask12"]), r["result"]) == (f(old[r["ticker"]]["bid12"]), f(old[r["ticker"]]["ask12"]), old[r["ticker"]]["result"]) for r in both)
    print(f"Dec 1-3: {len(new)} markets pulled, {failed} failed, {same} of {len(both)} match the saved quotes")
    if len(both) < 60 or same < 0.98 * len(both): raise SystemExit("CHECK FAILED")
    print("CHECK OK")


def report(rows):
    b, w = score(rows), score(rows, worse=0.01); m = sum(x[1] for x in w)
    say = "TOO FEW BETS, no verdict" if len(w) < 15 else "PASS (earns a live paper rule)" if m > 0 else "NOT PASSED, drop it"
    L = ["# \"Rain is overpriced at midday\": the one-time test", "", f"Run {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC. {len(rows)} settled markets, {FIRST} to {LAST}. Fake money, $10 a bet, after fees.", "",
         "| Version | Bets | Won | Average price | Profit | t by day |", "|---|---|---|---|---|---|", line("**1c worse (the test)**", w), line("at the saved ask", b), line("2c worse", score(rows, worse=0.02)), "",
         f"**Verdict: {say}.** {len(w)} bets, {money(m)} paying 1 cent more.", "", "## Other prices for \"rain\" (information only, not a new rule)", "", "| Rain priced | Bets | Won | Average price | Profit | t by day |", "|---|---|---|---|---|---|"]
    L += [line(f"{lo}-{lo + 10}c", score(rows, lo / 100, lo / 100 + 0.0999)) for lo in range(10, 90, 10)]
    return "\n".join(L) + "\n"


def final():
    if os.path.exists(REPORT): print("Already scored. This test runs once."); return
    if dt.datetime.now(dt.timezone.utc) < OPENS: print("Too early: the last test day has not settled. Nothing was pulled."); return
    rows, failed = pull(FIRST, LAST); last = sum(r["day"] == LAST.isoformat() for r in rows)
    if failed > 0.02 * len(rows) or last < 30: raise SystemExit(f"Not scored: {failed} downloads failed, {last} markets settled for {LAST}. It will try again at the next set time.")
    with open(os.path.join(OUT, "rain_midday_quotes.csv"), "w", newline="") as fh: w = csv.DictWriter(fh, list(rows[0])); w.writeheader(); w.writerows(rows)
    text = report(rows); open(REPORT, "w").write(text); print(text)


def older():
    sys.path[:0] = [os.path.join(ROOT, "backtest")]
    import weather_backtest as wb
    found = {}
    for q in ({"category": "Climate and Weather"}, {}):
        cur = None
        for _ in range(40):
            res = wb.kalshi("/series", {"limit": 1000, **q, **({"cursor": cur} if cur else {})}) or {}
            for x in res.get("series") or []:
                if "rain" in (x.get("ticker", "") + " " + x.get("title", "")).lower().replace("ukrain", "").replace("train", "").replace("bahrain", "") and x.get("category") == "Climate and Weather": found[x["ticker"]] = x
            cur = res.get("cursor")
            if not cur: break
    for t, x in sorted(found.items()):
        ms = wb.list_settled_markets(t); d = sorted(m.get("close_time", "")[:10] for m in ms)
        print("SERIES", t, "|", x.get("title"), "|", x.get("frequency"), "|", len(ms), "settled |", (d[0], d[-1]) if d else "", "|", ms[0]["ticker"] if ms else "", flush=True)


if __name__ == "__main__": {"check": check, "score": final, "older": older}[sys.argv[1]]()
