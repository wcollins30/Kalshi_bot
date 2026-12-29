"""Live screen for the Bitcoin bot. On the server, type:  btc      (Ctrl+C closes it; the bot keeps running)
Read-only: it shows what the bot saves and can't change anything."""
import csv, datetime as dt, glob, json, os, shutil, sys, time
from zoneinfo import ZoneInfo

DATA = os.environ.get("BTC15_DATA", "/home/bot/btc15-data")
LINE = "-" * 46
CENTRAL = ZoneInfo("America/Chicago")
saved = dict(at=-1e9)


def rows(path):
    try:
        with open(path, newline="") as fh: return list(csv.DictReader(fh))
    except OSError: return []


def num(x):
    try: return float(x)
    except (TypeError, ValueError): return None


def pct(x): return "  --" if x is None else f"{x * 100:3.0f}%"
def money(x): return f"{'-' if x < 0 else '+'}${abs(x):,.2f}"


def now_part(s, now):
    if not s: return ["Starting up. Nothing saved yet."]
    if 5 < now - s["time"] <= 90: return ["Between windows. The next one starts soon."]
    if now - s["time"] > 90:
        return [f"NO UPDATE for {(now - s['time']) / 60:.0f} min. Tell Claude if this stays."]
    left = max(0, int(s["left"])); L = [f"Window ends in {left // 60}:{left % 60:02d}"]
    if s["index"] is None: return L + ["Joined mid-window. Predictions start with the", "next one."]
    lead = s["index"] - s["strike"]
    L += [f"Bitcoin ${s['index']:,.0f}, {'ahead' if lead >= 0 else 'behind'} by ${abs(lead):,.0f}", f"Needs to finish at ${s['strike']:,.0f} or higher for YES", "", "CHANCE OF YES"]
    k = None if s["yes_bid"] is None else (s["yes_bid"] + s["yes_ask"]) / 2
    if s["learner"] is not None: note = ""
    elif left < 60: note = "  (quiet in the last minute)"
    elif not s["has_weights"]: note = "  (still studying)"
    else: note = "  (missing data)"
    L += [f"  Learner {pct(s['learner'])}{note}", f"  Formula {pct(s['model'])}" + ("" if s["model"] is not None else "  (warming up)"), f"  Kalshi  {pct(k)}"]
    if s["learner"] is not None and k is not None:
        d = (s["learner"] - k) * 100
        L += ["", "WHAT THE LEARNER IS THINKING", "  " + ("About the same as Kalshi." if abs(d) < 3 else f"YES is {abs(d):.0f} points {'more' if d > 0 else 'less'} likely than Kalshi says.")]
        L.append(f"  A normal move from here is about ${s['likely']:,.0f}.")
        j = s["jumpy"]; L.append("  Bitcoin is " + ("calmer than" if j < 0.7 else "jumpier than" if j > 1.4 else "about as jumpy as") + " its last 24 hours.")
        L.append(f"  Last 5 minutes: {'up' if s['m5'] >= 0 else 'down'} ${abs(s['m5'] * s['index']):,.0f}.")
    return L


def past_part(checks):
    done = [c for c in checks if c["secs_left"] == "300" and c["result"] in ("yes", "no")][-5:]
    L = ["LAST 5 WINDOWS (chance of YES, 5 min left)"]
    if not done: return L + ["  None finished yet."]
    L.append("  Ended  Learner  Formula  Kalshi  Result")
    hits = []
    for c in reversed(done):
        p = num(c["learner"]); k = (float(c["yes_bid"]) + float(c["yes_ask"])) / 2
        ok = None if p is None else (p >= 0.5) == (c["result"] == "yes"); hits += [] if ok is None else [ok]
        end = dt.datetime.fromtimestamp(int(c["open"]) + 900, CENTRAL).strftime("%I:%M")
        L.append(f"  {end}  {pct(p):>6}  {pct(num(c['model'])):>7}  {pct(k):>6}   {c['result'].upper():<3} " + ("" if ok is None else "right" if ok else "WRONG"))
    if hits: L.append(f"  Learner picked the right side {sum(hits)} of {len(hits)}.")
    return L


def score_part(checks):
    """Learner, formula and Kalshi graded on exactly the same moments."""
    xs = [c for c in checks if num(c["learner"]) is not None and c["result"] in ("yes", "no")]
    if not xs: return ["SCORE", "  Nothing to score yet."]
    odds = {"Learner": lambda c: float(c["learner"]), "Formula": lambda c: float(c["model"]),
            "Kalshi": lambda c: (float(c["yes_bid"]) + float(c["yes_ask"])) / 2}
    wins = {}
    for c in xs: wins.setdefault(c["ticker"], []).append(c)
    miss = lambda f, cs: sum((f(c) - (c["result"] == "yes")) ** 2 for c in cs) / len(cs)
    avg = {k: miss(f, xs) for k, f in odds.items()}
    right = {k: sum(1 if (f(c) > 0.5) == (c["result"] == "yes") else 0 for c in xs if f(c) != 0.5) / max(sum(f(c) != 0.5 for c in xs), 1) for k, f in odds.items()}
    beat = {k: sum(miss(odds[k], cs) < miss(odds["Kalshi"], cs) for cs in wins.values()) for k in ("Learner", "Formula")}
    n = len(wins); row = lambda name, cells: f"  {name:<18}" + "".join(f"{c:>9}" for c in cells)
    return [f"SCORE over {n:,} window{'s' if n != 1 else ''}", row("", odds), row("Miss (lower=best)", [f"{v:.3f}" for v in avg.values()]),
            row("Right side", [f"{v:.0%}" for v in right.values()]), row("Closer than Kalshi", [f"{v / n:.0%}" for v in beat.values()] + ["--"]),
            f"  Best so far: {min(avg, key=avg.get)}. " + (f"Too early to judge ({n:,} of 2,000)." if n < 2000 else "Ready to judge.")]


def bets_part(trades):
    b = [t for t in trades if t["kind"] == "bet"]; done = [t for t in b if t["status"] == "settled"]
    L = ["PRETEND BETS (made by the formula)"]
    if not b: return L + ["  None yet."]
    L.append(f"  {len(done)} finished, {sum(float(t['pnl']) > 0 for t in done)} won, {money(sum(float(t['pnl']) for t in done))}. {len(b) - len(done)} open.")
    for t in b[-3:][::-1]:
        L.append(f"  {t['side']:<3} at {float(t['price']) * 100:.0f}c: " + ("still open" if t["status"] == "open" else f"{'won' if float(t['pnl']) > 0 else 'lost'} {money(float(t['pnl']))}"))
    return L


def files(now):
    """The saved results, reread every 10 seconds (they only change a few times per window)."""
    if not 0 <= now - saved["at"] < 10:
        checks = [r for f in sorted(glob.glob(os.path.join(DATA, "checks", "*.csv"))) for r in rows(f)]
        saved.update(at=now, checks=sorted(checks, key=lambda c: int(c["open"] or 0)), trades=rows(os.path.join(DATA, "btc15_trades.csv")),
                     hist=rows(os.path.join(DATA, "learner_history.csv")))
    return saved


def screen(now, height=999):
    """Most important part first; parts that don't fit a small window are left out instead of scrolling the top away."""
    try: s = json.load(open(os.path.join(DATA, "raw", "live.json")))
    except (OSError, ValueError): s = None
    f = files(now); hist = f["hist"]
    study = (f"Last studied {dt.datetime.fromisoformat(hist[-1]['trained']).astimezone(CENTRAL):%b %d %I:%M %p}, {int(hist[-1]['windows']):,} windows."
             if hist else "First study session not finished yet.")
    end = [LINE, "Ctrl+C closes this. The bot keeps running."]
    out = ["BITCOIN BOT - PAPER ONLY", LINE, *now_part(s, now)]; cut = False
    for part in (past_part(f["checks"]), score_part(f["checks"]), bets_part(f["trades"]), [study]):
        if len(out) + 1 + len(part) + len(end) + 1 < height: out += [LINE, *part]
        else: cut = True
    if cut: end[0] = "For the rest, type:  btc once"
    return "\n".join(out + end)


if __name__ == "__main__":
    if "once" in sys.argv: print(screen(time.time())); sys.exit()
    try:
        while True:
            print("\033[H\033[2J" + screen(time.time(), shutil.get_terminal_size((80, 24)).lines), flush=True); time.sleep(1)
    except KeyboardInterrupt: print("\nClosed. The bot is still running.")
