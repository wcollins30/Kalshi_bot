"""Live dashboard. On the server type:  bots       everything on one screen (btc does the same)
                                     bots eth   one coin up close: btc, eth or sol
Ctrl+C closes it; the bots keep running.
Read-only: it shows what the bots save and can't change anything."""
import csv, datetime as dt, glob, json, os, shutil, sys, time
from zoneinfo import ZoneInfo

HOME = os.environ.get("BOTS_HOME", "/home/bot"); LINK = os.environ.get("LINK_STATE", "/var/lib/kalshi-link/state.json")
COINS = ("BTC", "ETH", "SOL"); FULL = dict(BTC="Bitcoin", ETH="Ethereum", SOL="Solana")
LINE = "-" * 56
CENTRAL = ZoneInfo("America/Chicago")
saved = {}
calls = {}                                     # coin -> window, seconds left when last seen, and the call locked at 5 minutes left


def rows(path):
    try:
        with open(path, newline="") as fh: return list(csv.DictReader(fh))
    except OSError: return []


def num(x):
    try: return float(x)
    except (TypeError, ValueError): return None


def pct(x): return "  --" if x is None else f"{x * 100:3.0f}%"
def call(p):
    """The side it leans to and how sure it is: 0.34 -> 'Lower 66%'."""
    return "--" if p is None else f"Higher {p * 100:.0f}%" if p >= 0.5 else f"Lower {(1 - p) * 100:.0f}%"
def money(x): return f"{'-' if x < 0 else '+'}${abs(x):,.2f}"


def dollars(x, coin, sign=False):
    d = {"BTC": 0, "ETH": 2, "SOL": 3}[coin]; v = f"${abs(x):,.{d}f}"
    return ("-" if x < 0 else "+") + v if sign else v


def now_part(s, now, coin):
    if not s: return ["Starting up. Nothing saved yet."]
    if 5 < now - s["time"] <= 90: return ["Between windows. The next one starts soon."]
    if now - s["time"] > 90:
        return [f"NO UPDATE for {(now - s['time']) / 60:.0f} min. Tell Claude if this stays."]
    left = max(0, int(s["left"])); L = [f"Window ends in {left // 60}:{left % 60:02d}"]
    if s["index"] is None: return L + ["Joined mid-window. Predictions start with the", "next one."]
    lead = s["index"] - s["strike"]
    L += [f"{FULL[coin]} {dollars(s['index'], coin)}, {'ahead' if lead >= 0 else 'behind'} by {dollars(abs(lead), coin)}", f"Target: {dollars(s['strike'], coin)}", "", "CHANCE IT FINISHES HIGHER (YES)"]
    k = None if s["yes_bid"] is None else (s["yes_bid"] + s["yes_ask"]) / 2
    if s["learner"] is not None: note = ""
    elif left < 60: note = "  (quiet in the last minute)"
    elif not s["has_weights"]: note = "  (still studying)"
    else: note = "  (missing data)"
    L += [f"  Learner {pct(s['learner'])}{note}", f"  Formula {pct(s['model'])}" + ("" if s["model"] is not None else "  (warming up)"), f"  Kalshi  {pct(k)}"]
    if s["learner"] is not None:
        L += ["", "PREDICTION FOR THIS WINDOW", f"  {call(s['learner'])}", f"  Likely finish {dollars(s['index'] - s['likely'], coin)} to {dollars(s['index'] + s['likely'], coin)}"]
    if s["learner"] is not None and k is not None:
        d = (s["learner"] - k) * 100
        L += ["", "WHAT THE LEARNER IS THINKING", "  " + ("About the same as Kalshi." if abs(d) < 3 else f"YES is {abs(d):.0f} points {'more' if d > 0 else 'less'} likely than Kalshi says.")]
        L.append(f"  A normal move from here is about {dollars(s['likely'], coin)}.")
        j = s["jumpy"]; L.append(f"  {FULL[coin]} is " + ("calmer than" if j < 0.7 else "jumpier than" if j > 1.4 else "about as jumpy as") + " its last 24 hours.")
        L.append(f"  Last 5 minutes: {'up' if s['m5'] >= 0 else 'down'} {dollars(abs(s['m5'] * s['index']), coin)}.")
    return L


def past_part(checks):
    done = [c for c in checks if c["secs_left"] == "300" and c["result"] in ("yes", "no")][-5:]
    L = ["LAST 5 WINDOWS (calls with 5 min left)"]
    if not done: return L + ["  None finished yet."]
    L.append(f"  {'Ended':<8}{'Learner':<15}{'Formula':<15}Kalshi")
    mark = lambda p, c: "--" if p is None else call(p) + (" +" if (p >= 0.5) == (c["result"] == "yes") else " -")
    for c in reversed(done):
        end = dt.datetime.fromtimestamp(int(c["open"]) + 900, CENTRAL).strftime("%I:%M")
        L.append(f"  {end:<8}{mark(num(c['learner']), c):<15}{mark(num(c['model']), c):<15}{mark((float(c['yes_bid']) + float(c['yes_ask'])) / 2, c)}")
    return L + ["  (+ called it right, - called it wrong)"]


ODDS = {"Learner": lambda c: float(c["learner"]), "Formula": lambda c: float(c["model"]),
        "Kalshi": lambda c: (float(c["yes_bid"]) + float(c["yes_ask"])) / 2}


def grade(checks):
    """Learner, formula and Kalshi graded on exactly the same moments. None until something has finished."""
    xs = [c for c in checks if num(c["learner"]) is not None and c["result"] in ("yes", "no")]
    if not xs: return None
    wins = {}
    for c in xs: wins.setdefault(c["ticker"], []).append(c)
    miss = lambda f, cs: sum((f(c) - (c["result"] == "yes")) ** 2 for c in cs) / len(cs)
    right = lambda f: sum((f(c) > 0.5) == (c["result"] == "yes") for c in xs if f(c) != 0.5) / max(sum(f(c) != 0.5 for c in xs), 1)
    return dict(n=len(wins), miss={k: miss(f, xs) for k, f in ODDS.items()}, right={k: right(f) for k, f in ODDS.items()},
                beat={k: sum(miss(ODDS[k], cs) < miss(ODDS["Kalshi"], cs) for cs in wins.values()) / len(wins) for k in ("Learner", "Formula")})


def score_part(g):
    if not g: return ["SCORE", "  Nothing to score yet."]
    n = g["n"]; row = lambda name, cells: f"  {name:<18}" + "".join(f"{c:>9}" for c in cells)
    return [f"SCORE over {n:,} window{'s' if n != 1 else ''}", row("", ODDS), row("Miss (lower=best)", [f"{v:.3f}" for v in g["miss"].values()]),
            row("Right side", [f"{v:.0%}" for v in g["right"].values()]), row("Closer than Kalshi", [f"{v:.0%}" for v in g["beat"].values()] + ["--"]),
            f"  Best so far: {min(g['miss'], key=g['miss'].get)}. " + (f"Too early to judge ({n:,} of 2,000)." if n < 2000 else "Ready to judge.")]


def bets_part(trades):
    b = [t for t in trades if t["kind"] == "bet"]; done = [t for t in b if t["status"] == "settled"]
    L = ["PRETEND BETS (made by the formula)"]
    if not b: return L + ["  None yet."]
    L.append(f"  {len(done)} finished, {sum(float(t['pnl']) > 0 for t in done)} won, {money(sum(float(t['pnl']) for t in done))}. {len(b) - len(done)} open.")
    for t in b[-3:][::-1]:
        L.append(f"  {t['side']:<3} at {float(t['price']) * 100:.0f}c: " + ("still open" if t["status"] == "open" else f"{'won' if float(t['pnl']) > 0 else 'lost'} {money(float(t['pnl']))}"))
    return L


def files(now, coin):
    """A coin's saved results, reread every 10 seconds (they only change a few times per window)."""
    f = saved.setdefault(coin, dict(at=-1e9)); data = f"{HOME}/{coin.lower()}15-data"
    if not 0 <= now - f["at"] < 10:
        checks = [r for p in sorted(glob.glob(f"{data}/checks/*.csv")) for r in rows(p)]
        f.update(at=now, checks=sorted(checks, key=lambda c: int(c["open"] or 0)), trades=rows(f"{data}/{coin.lower()}15_trades.csv"),
                 hist=rows(f"{data}/learner_history.csv"), on=os.path.isdir(data))
        f["grade"] = grade(f["checks"])
    return f


def live(coin):
    try: return json.load(open(f"{HOME}/{coin.lower()}15-data/raw/live.json"))
    except (OSError, ValueError): return None


def when(t): return dt.datetime.fromtimestamp(t, CENTRAL).strftime("%b %d %I:%M %p")


def fit(first, parts, end, height, hint):
    """Most important part first; parts that don't fit a small window are left out instead of scrolling the top away."""
    out, cut = list(first), False
    for p in parts:
        if len(out) + 1 + len(p) + len(end) + 2 < height: out += [LINE, *p]
        else: cut = True
    return "\n".join(out + [f"For the rest, type:  {hint}" if cut else LINE, *end])


def one_coin(coin, now, height=999):
    f = files(now, coin); hist = f["hist"]
    study = [f"Last studied {when(dt.datetime.fromisoformat(hist[-1]['trained']).timestamp())}, {int(hist[-1]['windows']):,} windows." if hist
             else "First study session not finished yet."]
    return fit([f"{FULL[coin].upper()} BOT - PAPER ONLY", LINE, *now_part(live(coin), now, coin)],
               [past_part(f["checks"]), score_part(f["grade"]), bets_part(f["trades"]), study], ["Ctrl+C closes this. The bot keeps running."], height, f"bots {coin.lower()} once")


# ---------------------------------------------------------------- everything on one screen

def everything(now, height=999):
    fs = {c: files(now, c) for c in COINS}; ls = {c: live(c) for c in COINS}
    ok = {c: ls[c] is not None and now - ls[c]["time"] <= 90 for c in COINS}; left = [ls[c]["left"] - (now - ls[c]["time"]) for c in COINS if ok[c]]
    row = lambda name, f: f"{name:<14}" + "".join(f"{f(c):>14}" for c in COINS)
    kalshi = lambda s: None if s["yes_bid"] is None else (s["yes_bid"] + s["yes_ask"]) / 2
    def see(key):
        def cell(c):
            s = ls[c]
            if not fs[c]["on"]: return "not yet"
            if not ok[c]: return "off?" if s else "starting"
            if s["index"] is None: return "waiting"
            if key == "price": return dollars(s["index"], c)
            if key == "lead": return dollars(s["index"] - s["strike"], c, True)
            if key == "kalshi": return pct(kalshi(s)).strip()
            if key in ("learner", "model"): return pct(s[key]).strip()
            if key == "call": return locked(c, s)
            if s["learner"] is None: return "quiet" if s["left"] < 60 and s["has_weights"] else "--"
            if key == "gap":
                if kalshi(s) is None: return "--"
                d = round((kalshi(s) - s["learner"]) * 100); return "about right" if abs(d) < 3 else f"{abs(d)} too {'high' if d > 0 else 'low'}"
            if key == "mood": return "calm" if s["jumpy"] < 0.7 else "jumpy" if s["jumpy"] > 1.4 else "normal"
            return ("up " if s["m5"] >= 0 else "down ") + dollars(abs(s["m5"] * s["index"]), c)
        return cell
    clock = f"{int(max(0, max(left))) // 60}:{int(max(0, max(left))) % 60:02d}" if left else "--"
    top = [f"KALSHI BOTS - PAPER ONLY{when(now):>32}", LINE, f"{'Ends in ' + clock:<14}" + "".join(f"{c:>14}" for c in COINS), row("Price", see("price")), row("vs target", see("lead")),
           "CHANCE IT FINISHES HIGHER (YES)", row("  Learner", see("learner")), row("  Formula", see("model")), row("  Kalshi", see("kalshi"))]
    guess = ["CALL FOR THIS WINDOW (locks at 5 min left)", row("  Learner", see("call"))]
    think = ["WHAT THE LEARNERS ARE THINKING", row("  Kalshi is", see("gap")), row("  Mood", see("mood")), row("  Last 5 min", see("last"))]
    g = {c: fs[c]["grade"] for c in COINS}; bets = {c: [t for t in fs[c]["trades"] if t["kind"] == "bet" and t["status"] == "settled"] for c in COINS}
    score = ["SCORE (average miss, lower is better)", *[row(f"  {k}", lambda c, k=k: f"{g[c]['miss'][k]:.3f}" if g[c] else "--") for k in ODDS],
             row("  Windows", lambda c: f"{g[c]['n'] if g[c] else 0:,}")]
    rd = [t for t in files_rain(now) if t["status"] == "settled"]
    play = ["FINISHED BETS (coin bets are the formula's)", row("  Won", lambda c: f"{sum(float(t['pnl']) > 0 for t in bets[c])} of {len(bets[c])}"),
            row("  Profit", lambda c: money(sum(float(t["pnl"]) for t in bets[c]))), f"  No-rain: {sum(float(t['pnl']) > 0 for t in rd)} of {len(rd)} won, {money(sum(float(t['pnl']) for t in rd))}"]
    done = {c: [x for x in fs[c]["checks"] if x["secs_left"] == "300" and x["result"] in ("yes", "no")][-5:][::-1] for c in COINS}
    def past(i):
        def cell(c):
            if i >= len(done[c]): return "--"
            x = done[c][i]; p = num(x["learner"])
            return "--" if p is None else call(p) + (" +" if (p >= 0.5) == (x["result"] == "yes") else " -")
        return cell
    last = ["LAST 5 CALLS (+ right, - wrong)", *[row(f"  {['Newest', '2nd', '3rd', '4th', '5th'][i]}", past(i)) for i in range(5)]]
    study = ["LEARNERS LAST STUDIED", *[f"  {c}  " + (when(dt.datetime.fromisoformat(fs[c]["hist"][-1]["trained"]).timestamp()) if fs[c]["hist"] else "not yet") for c in COINS]]
    new = version_two(now, row)
    try: st = json.load(open(LINK)); link = ["GITHUB LINK", "  " + str(st.get("note", "on"))[:56]]
    except (OSError, ValueError): link = ["GITHUB LINK", "  Not set up yet."]
    return fit(top, [guess, think, new, play, score, last, study, link], ["Up close: bots btc, bots eth, bots sol. Ctrl+C closes."], height, "bots once")


def locked(coin, s):
    """The learner's call the moment 5 minutes are left, the same one the last-5 list grades. It never changes after that."""
    k = calls.get(coin)
    if not k or k["window"] != s["ticker"]: k = calls[coin] = dict(window=s["ticker"], left=None, call=None)
    if k["call"] is None and k["left"] is not None and k["left"] > 300 >= s["left"] > 290 and s["learner"] is not None: k["call"] = call(s["learner"])
    if s["left"] > 300 or k["call"] is None: k["left"] = s["left"] if s["left"] > 300 else k["left"]
    return k["call"] or ("at 5:00" if s["left"] > 300 else "not seen")


def version_two(now, row):
    """The version 2 bot: its odds now and each rule's finished bets."""
    f = saved.setdefault("two", dict(at=-1e9))
    if not 0 <= now - f["at"] < 10: f.update(at=now, on=os.path.isdir(f"{HOME}/index15-data"), rows=rows(f"{HOME}/index15-data/index15_trades.csv"))
    if not f["on"]: return ["VERSION 2 BOT", "  Not started yet."]
    try: s = json.load(open(f"{HOME}/index15-data/raw/live.json"))
    except (OSError, ValueError): return ["VERSION 2 BOT", "  Waiting for the Kalshi key."]
    if now - s["time"] > 30: return ["VERSION 2 BOT", f"  NO UPDATE for {(now - s['time']) / 60:.0f} min."]
    done = [t for t in f["rows"] if t["kind"] == "bet" and t["status"] == "settled"]; odds = lambda i: lambda c: pct(s["coins"][c]["odds"][i]).strip()
    def rule(k): xs = [t for t in done if t["rule"] == k]; return f"  {k:<10}{sum(float(t['pnl']) > 0 for t in xs)} of {len(xs)} won, {money(sum(float(t['pnl']) for t in xs))}"
    return ["VERSION 2 BOT (official index, pretend bets)", row("  Catch-up", odds(1)), row("  Level", odds(0)), *[rule(k) for k in ("catchup", "level", "lastmin")]]


def files_rain(now):
    f = saved.setdefault("rain", dict(at=-1e9))
    if not 0 <= now - f["at"] < 10: f.update(at=now, rows=rows(f"{HOME}/norain-data/norain_trades.csv"))
    return f["rows"]


if __name__ == "__main__":
    pick = [a.upper() for a in sys.argv[1:] if a.upper() in COINS]; show = (lambda *a: one_coin(pick[0], *a)) if pick else everything
    if "once" in sys.argv: print(show(time.time())); sys.exit()
    try:
        while True:
            print("\033[H\033[2J" + show(time.time(), shutil.get_terminal_size((80, 24)).lines), flush=True); time.sleep(1)
    except KeyboardInterrupt: print("\nClosed. The bots are still running.")
