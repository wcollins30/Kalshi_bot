"""Live dashboard. On the server type:  bots       everything on one screen (btc does the same)
                                     bots eth   one coin up close: btc, eth, sol or near
A wide window (fullscreen) shows two columns, a very wide one three.
Ctrl+C closes it; the bots keep running.
Read-only: it shows what the bots save and can't change anything."""
import csv, datetime as dt, glob, json, math, os, re, shutil, sys, time
from zoneinfo import ZoneInfo

HOME = os.environ.get("BOTS_HOME", "/home/bot"); LINK = os.environ.get("LINK_STATE", "/var/lib/kalshi-link/state.json")
COINS = ("BTC", "ETH", "SOL"); FULL = dict(BTC="Bitcoin", ETH="Ethereum", SOL="Solana", NEAR="NEAR")
WIDE = 70; LINE = "─" * WIDE
PLAIN = not sys.stdout.isatty() or "NO_COLOR" in os.environ
if os.environ.get("FORCE_COLOR"): PLAIN = False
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


def tint(code, text): return text if PLAIN else f"\033[{code}m{text}\033[0m"
def good(text): return tint("1;32", text)
def bad(text): return tint("1;31", text)
def head(text): return tint("1;36", text)
def dim(text): return tint("90", text)
def by_sign(x, text): return good(text) if x > 0 else bad(text) if x < 0 else text


def pct(x): return "  --" if x is None else f"{x * 100:3.0f}%"
def call(p):
    """The side it leans to and how sure it is: 0.34 -> 'Lower 66%'."""
    return "--" if p is None else f"Higher {p * 100:.0f}%" if p >= 0.5 else f"Lower {(1 - p) * 100:.0f}%"
def money(x): return f"{'-' if x < 0 else '+'}${abs(x):,.2f}"


def dollars(x, coin, sign=False):
    d = {"BTC": 0, "ETH": 2, "SOL": 3, "NEAR": 4}[coin]; v = f"${abs(x):,.{d}f}"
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
    return L


def thinking_part(s, now, coin):
    if not s or now - s["time"] > 5 or s["index"] is None: return []
    L = []; k = None if s["yes_bid"] is None else (s["yes_bid"] + s["yes_ask"]) / 2
    if s["learner"] is not None:
        L += ["PREDICTION FOR THIS WINDOW", f"  {call(s['learner'])}", f"  Likely finish {dollars(s['index'] - s['likely'], coin)} to {dollars(s['index'] + s['likely'], coin)}"]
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
    mark = lambda p, c: "--" if p is None else call(p) + (" ✓" if (p >= 0.5) == (c["result"] == "yes") else " ✗")
    for c in reversed(done):
        end = dt.datetime.fromtimestamp(int(c["open"]) + 900, CENTRAL).strftime("%I:%M")
        L.append(f"  {end:<8}{mark(num(c['learner']), c):<15}{mark(num(c['model']), c):<15}{mark((float(c['yes_bid']) + float(c['yes_ask'])) / 2, c)}")
    return L + ["  (✓ called it right, ✗ called it wrong)"]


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


def learner_bets(checks):
    """What the learner's own bets would have made, by the NEAR bot's rule, from the odds and prices saved at 12, 10, 8, 5, 3, 2 and 1 minutes left:
    the first moment in a window with 5+ points of edge after fees, gap 5c or less, 5-95c, $10. Finished windows only. Unlike a live bet, it can't
    check that the price was still there a second later, so it flatters the learner a little. Same shape as a finished bet, so the scoreboard can add it up."""
    out, done = [], set()
    for c in sorted(checks, key=lambda c: (int(c["open"] or 0), -int(c["secs_left"]))):
        q, b, a = num(c["learner"]), num(c["yes_bid"]), num(c["yes_ask"])
        if c["ticker"] in done or c["result"] not in ("yes", "no") or None in (q, b, a) or a - b > 0.05 + 1e-9: continue
        best = None
        for side, p, w in (("yes", a, q), ("no", round(1 - b, 4), 1 - q)):
            if not 0.05 - 1e-9 <= p <= 0.95 + 1e-9: continue
            n = max(int(10 / p + 1e-9), 1); fee = math.ceil(0.07 * n * p * (1 - p) * 100 - 1e-9) / 100; edge = w - p - fee / n
            if edge >= 0.05 and (best is None or edge > best[0]): best = (edge, round(n * (side == c["result"]) - n * p - fee, 2))
        if best: done.add(c["ticker"]); out.append(dict(pnl=best[1]))
    return out


def score_part(g):
    if not g: return ["SCORE", "  Nothing to score yet."]
    n = g["n"]; row = lambda name, cells: f"  {name:<18}" + "".join(f"{c:>9}" for c in cells)
    return [f"SCORE over {n:,} window{'s' if n != 1 else ''}", row("", ODDS), row("Miss (lower=best)", [f"{v:.3f}" for v in g["miss"].values()]),
            row("Right side", [f"{v:.0%}" for v in g["right"].values()]), row("Closer than Kalshi", [f"{v:.0%}" for v in g["beat"].values()] + ["--"]),
            f"  Best so far: {min(g['miss'], key=g['miss'].get)}. " + (f"Too early to judge ({n:,} of 2,000)." if n < 2000 else "Ready to judge.")]


def bets_part(trades, by="formula"):
    b = [t for t in trades if t["kind"] == "bet"]; done = [t for t in b if t["status"] == "settled"]
    L = [f"PRETEND BETS (made by the {by})"]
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
        f["grade"], f["lbets"] = grade(f["checks"]), learner_bets(f["checks"])
    return f


def live(coin):
    try: return json.load(open(f"{HOME}/{coin.lower()}15-data/raw/live.json"))
    except (OSError, ValueError): return None


def when(t): return dt.datetime.fromtimestamp(t, CENTRAL).strftime("%b %d %I:%M %p")


def fit(first, parts, end, height, hint):
    """Most important part first; parts that don't fit a small window are left out instead of scrolling the top away."""
    out, cut = list(first), False
    for p in parts:
        if not p: continue
        if len(out) + 1 + len(p) + len(end) + 2 < height: out += [LINE, *p]
        else: cut = True
    return "\n".join(out + [f"For the rest, type:  {hint}" if cut else LINE, *end])


def one_coin(coin, now, height=999):
    f = files(now, coin); hist = f["hist"]
    study = [f"Last studied {when(dt.datetime.fromisoformat(hist[-1]['trained']).timestamp())}, {int(hist[-1]['windows']):,} windows." if hist
             else "First study session not finished yet."]
    s = live(coin); caps = lambda L: [head(L[0]), *L[1:]] if L else L
    return fit([head(f"{FULL[coin].upper()} BOT") + dim("  paper only"), LINE, *caps(score_part(f["grade"])), LINE, *now_part(s, now, coin)],
               [caps(bets_part(f["trades"], "learner" if coin == "NEAR" else "formula")), caps(past_part(f["checks"])), caps(thinking_part(s, now, coin)), study], ["Ctrl+C closes this. The bot keeps running."], height, f"bots {coin.lower()} once")


# ---------------------------------------------------------------- everything on one screen

def table(name, cells, paint=None, label=None):
    """One row. Color goes on after the spacing, so the columns always line up."""
    left = f"{name:<18}"; out = label(left) if label else left
    for i, c in enumerate(cells): t = f"{c:>13}"; out += paint(i, t) if paint else t
    return out


def scoreboard(now, fs):
    """(version 2's two lines, the rest of the score). Always on screen. Only finished bets and finished windows count, so it moves only when something settles."""
    two, state = version_two(now); done = {c: [t for t in fs[c]["trades"] if t["kind"] == "bet" and t["status"] == "settled"] for c in COINS}
    second = {c: [t for t in two if t["coin"] == c] for c in COINS}; rain = [t for t in files_rain(now) if t["status"] == "settled"]
    total = lambda xs: sum(float(t["pnl"]) for t in xs); won = lambda xs: f"{sum(float(t['pnl']) > 0 for t in xs)} of {len(xs)}" if xs else "--"
    def pair(name, by, label=None):
        cols = [by[c] for c in COINS]; cols.append([t for x in cols for t in x]); m = [total(x) for x in cols]
        return [table(name, [money(v) if x else "--" for v, x in zip(m, cols)], lambda i, t: by_sign(m[i], t), label), table("  bets won", [won(x) for x in cols], label=dim)]
    L = [table("SCOREBOARD", [*COINS, "ALL"], lambda i, t: head(t), head), *pair("First bots", done), *pair("Learners would", {c: fs[c]["lbets"] for c in COINS})]
    near = [t for t in files(now, "NEAR")["trades"] if t["kind"] == "bet" and t["status"] == "settled"]; n = total(near); s = live("NEAR")
    off = "" if s and now - s["time"] <= 90 else " (off?)"
    L.append(table("NEAR bot" + off, ["", "", won(near) if near else "", money(n) if near else "--"], lambda i, t: by_sign(n, t) if i == 3 else dim(t), bad if off else None))
    r = total(rain); L.append(table("No-rain bot", ["", "", won(rain) if rain else "", money(r) if rain else "--"], lambda i, t: by_sign(r, t) if i == 3 else dim(t)))
    for name, folder, note, val in (("Rain-now bot", "rainfast", lambda x: f"{x['signals']} reports", lambda x: x["profit"] if x["bets"] else None), ("Gap watcher", "gaps", lambda x: f"{x['gaps']} gaps", lambda x: None)):
        try: x = json.load(open(f"{HOME}/{folder}-data/live.json"))
        except (OSError, ValueError): x = None
        off = " (off?)" if x and now - x["time"] > 300 else ""; q = val(x) if x else None
        L.append(table(name + off, ["", "", note(x) if x else "", money(q) if q is not None else f"${x['profit']:,.0f} at most" if x and folder == "gaps" else "--"], lambda i, t, q=q: by_sign(q or 0, t) if i == 3 and q is not None else dim(t), bad if off else None))
    g = {c: fs[c]["grade"] for c in COINS}; L.append(table("AVERAGE MISS", [f"{g[c]['n']:,} windows" if g[c] else "--" for c in COINS] + ["low is good"], lambda i, t: dim(t), head))
    for k in ODDS:
        best = [bool(g[c]) and k == min(g[c]["miss"], key=g[c]["miss"].get) for c in COINS]
        L.append(table("  " + k, [f"{g[c]['miss'][k]:.3f}" if g[c] else "--" for c in COINS], lambda i, t, b=best: good(t) if b[i] else t))
    return pair("Version 2" + (state or " score"), second, bad if state else lambda t: tint("1", t)), L


def copy_part(now):
    """The copy bot, at the top of the screen (Will's ask, Dec 30, 2026). Reads its live totals and its summary, which it rewrites every minute."""
    try: x = json.load(open(f"{HOME}/copy-data/live.json"))
    except (OSError, ValueError): return [head("COPY BOT") + dim("  no numbers yet")]
    try: text = open(f"{HOME}/copy-data/copy_summary.md").read()
    except OSError: text = ""
    find = lambda pat: (re.search(pat, text) or [None, None])[1]; W = [(n, float(c.replace(",", "")), t, float(m.replace(",", ""))) for n, c, t, m in re.findall(r"^\| (\S+) \| ([\d,]+) \| ([\d,]+) \| ([+-][\d,.]+) \(", text, re.M)]
    traded = next((t for n, _, t, _ in W if n.startswith("**")), None); on = sorted((w for w in W if not w[0].startswith("**") and w[1]), key=lambda w: -w[3]); held, slow, days = find(r"positions worth (\$[\d,]+)"), find(r"a usual (\d+) seconds"), find(r"full days \((\d+) so far")
    row = lambda name, v, note, label: label(f"{name:<18}") + by_sign(v, f"{money(v):>13}") + dim("   " + note)
    L = [row("COPY BOT" + (" (off?)" if now - x["time"] > 300 else ""), x["profit"], " · ".join([f"{x['copied']:,.0f} bets of $2.50"] + ([f"${traded} in all"] if traded else [])), bad if now - x["time"] > 300 else head),
         row("  at their prices", x["theirs"], " · ".join(([f"{held} open"] if held else []) + ([f"{slow}s late"] if slow else []) + ([f"day {days}/21"] if days else [])), dim)]
    cells = [(f"{n[:15]:<15}", v) for n, _, _, v in on]
    return L + ["  " + "  ".join(n + by_sign(v, f"{'-' if v < 0 else '+'}${abs(v):,.0f}".rjust(7)) for n, v in cells[k:k + 3]) for k in range(0, min(len(cells), 6), 3)]


def every_bet(now):
    """Every paper bet of the bots on this server that has finished: (time, bot, what, profit), oldest first."""
    f = saved.setdefault("bets", dict(at=-1e9))
    if 0 <= now - f["at"] < 10: return f["rows"]
    out = []; add = lambda name, ts, what: [out.append((dt.datetime.fromisoformat(t["settled"]).timestamp(), name, what(t), float(t["pnl"]))) for t in ts if t.get("status") == "settled" and t.get("kind", "bet") == "bet" and t.get("settled") and num(t["pnl"]) is not None]
    side = lambda t: f"{'up' if t['side'] == 'YES' else 'down'} at {float(t['price']) * 100:.0f}c"
    for c in (*COINS, "NEAR"): add(f"{c} bot", files(now, c)["trades"], side)
    add("Version 2", version_two(now)[0], lambda t: f"{t['coin']} {side(t)}"); add("No-rain", files_rain(now), lambda t: f"{t['ticker'].split('-')[-1]} no rain at {float(t['price']) * 100:.0f}c"); add("Rain-now", rows(f"{HOME}/rainfast-data/rainfast.csv"), lambda t: f"{t['city']} rain at {float(t['ask']) * 100:.0f}c")
    f.update(at=now, rows=sorted(out)); return f["rows"]


GROUPS = (("BTC, ETH, SOL bots", ("BTC bot", "ETH bot", "SOL bot")), ("NEAR bot", ("NEAR bot",)), ("Version 2", ("Version 2",)), ("Rain bots", ("No-rain", "Rain-now")))


def today_part(now):
    t = dt.datetime.fromtimestamp(now, CENTRAL); start = t.replace(hour=0, minute=0, second=0, microsecond=0).timestamp(); L = [head("TODAY, SINCE MIDNIGHT") + dim("   finished bets")]
    for name, bots in GROUPS:
        xs = [b[3] for b in every_bet(now) if b[0] >= start and b[1] in bots]; m = sum(xs); L.append(f"  {name:<22}" + (by_sign(m, f"{money(m):>12}") + dim(f"   {sum(x > 0 for x in xs)} of {len(xs)} won") if xs else dim(f"{'--':>12}")))
    try: x = json.load(open(f"{HOME}/copy-data/live.json")); m, (n, w) = x["today"], x["done"]
    except (OSError, ValueError, KeyError): return L + [f"  {'Copy bot':<22}" + dim(f"{'--':>12}")]
    return L + [f"  {'Copy bot':<22}" + by_sign(m, f"{money(m):>12}") + dim(f"   {w} of {n} won, counts open bets too")]


def latest_part(now, n=8):
    xs = every_bet(now)[-n:][::-1]; return [head("LATEST RESULTS")] + [f"  {dim(dt.datetime.fromtimestamp(t, CENTRAL).strftime('%I:%M %p'))}  {bot:<10}{what:<26}" + by_sign(m, f"{money(m):>10}") for t, bot, what, m in xs] if xs else [head("LATEST RESULTS"), dim("  none yet")]


def progress_part(now, fs):
    """How far each test is from its one verdict. Not how well it is doing."""
    count = lambda name: sum(b[1] == name for b in every_bet(now)); two = version_two(now)[0]; days = 0
    try: days = int(re.search(r"full days \((\d+) so far", open(f"{HOME}/copy-data/copy_summary.md").read())[1])
    except (OSError, TypeError): pass
    try: gap = int(re.search(r"full days \((\d+) so far", open(f"{HOME}/gaps-data/gap_summary.md").read())[1])
    except (OSError, TypeError): gap = 0
    todo = [*[(f"{c} bot", count(f"{c} bot"), 500, "bets") for c in COINS], ("NEAR bot", count("NEAR bot"), 1000, "bets"), *[(f"Version 2 {k}", sum(t["rule"] == k for t in two), 1000, "bets") for k in ("catchup", "level", "lastmin")],
            ("Learners", min([fs[c]["grade"]["n"] if fs[c]["grade"] else 0 for c in COINS]), 2000, "windows"), ("No-rain bot", count("No-rain"), 500, "bets"), ("Rain-now bot", count("Rain-now"), 60, "bets"), ("Copy bot", days, 21, "days"), ("Gap watcher", gap, 14, "days")]
    L = [head("HOW CLOSE TO A VERDICT") + dim("   not how well it's doing")]
    for name, a, b, unit in todo: k = min(int(20 * a / b + 1e-9), 20); L.append(f"  {name:<20}" + tint("36", "█" * k) + dim("░" * (20 - k)) + f"  {a:,} of {b:,} {unit}")
    return L


seen_len = lambda t: len(re.sub(r"\033\[[0-9;]*m", "", t))


def side_by_side(title, columns, end, width, height):
    """Columns of parts next to each other, centered. A part that doesn't fit the window's height is left out, never cut in half."""
    full, cut = [], False
    for parts in columns:
        L = []
        for p in parts:
            if not p: continue
            if len(L) + bool(L) + len(p) + 4 < height: L += ([LINE] if L else []) + p
            else: cut = True
        full.append(L)
    n = len(columns); inner = n * WIDE + (n - 1) * 5; pad = " " * max((width - inner) // 2, 0); out = [title[0] + " " * max(inner - seen_len(title[0]) - seen_len(title[1]), 1) + title[1], "═" * inner]
    for i in range(max(map(len, full))):
        out.append(dim("  │  ").join((L[i] if i < len(L) else "") + " " * max(WIDE - seen_len(L[i] if i < len(L) else ""), 0) for L in full).rstrip())
    return "\n".join(pad + x for x in out + ["═" * inner, *end, *([dim("Some parts don't fit this height. Zoom out a little to see them.")] if cut else [])])


def everything(now, height=999, width=80):
    fs = {c: files(now, c) for c in COINS}; ls = {c: live(c) for c in COINS}
    ok = {c: ls[c] is not None and now - ls[c]["time"] <= 90 for c in COINS}; left = [ls[c]["left"] - (now - ls[c]["time"]) for c in COINS if ok[c]]
    def see(key):
        def cell(c):
            s = ls[c]
            if not fs[c]["on"]: return "not yet"
            if not ok[c]: return "off?" if s else "starting"
            if s["index"] is None: return "waiting"
            if key == "price": return dollars(s["index"], c)
            if key == "lead": return dollars(s["index"] - s["strike"], c, True)
            if key == "kalshi": return "--" if s["yes_bid"] is None else pct((s["yes_bid"] + s["yes_ask"]) / 2).strip()
            if key == "call": return locked(c, s)
            return pct(s[key]).strip()
        return [cell(c) for c in COINS]
    def show(name, key):
        v = see(key); return table(name, v, lambda i, t: bad(t) if v[i] == "off?" else (good(t) if v[i][0] == "+" else bad(t) if v[i][0] == "-" and v[i] != "--" else t) if key == "lead" else tint("1", t) if key == "call" else t)
    clock = f"{int(max(0, max(left))) // 60}:{int(max(0, max(left))) % 60:02d}" if left else "--"
    name = head("KALSHI BOTS") + dim("  paper only"); title = name + f"{when(now):>{WIDE - 23}}"
    two_score, score = scoreboard(now, fs)
    current = [table("NOW, ends in " + clock, [*COINS, "ALL"], lambda i, t: head(t), head), show("Price", "price"), show("Ahead or behind", "lead"),
               show("Learner says up", "learner"), show("Formula says up", "model"), show("Kalshi says up", "kalshi"), show("Learner's call", "call"), *two_score]
    top = [title, LINE, *copy_part(now), LINE, *current, LINE, *score]
    done = {c: [x for x in fs[c]["checks"] if x["secs_left"] == "300" and x["result"] in ("yes", "no")][-5:][::-1] for c in COINS}
    def past(i):
        v = []
        for c in COINS:
            x = done[c][i] if i < len(done[c]) else None; p = num(x["learner"]) if x else None
            v.append("--" if p is None else ("up" if p >= 0.5 else "down") + f" {max(p, 1 - p) * 100:.0f}%" + (" ✓" if (p >= 0.5) == (x["result"] == "yes") else " ✗"))
        return table(["Newest", "2nd", "3rd", "4th", "5th"][i], v, lambda j, t: good(t) if t.endswith("✓") else bad(t) if t.endswith("✗") else t)
    last = [table("LAST 5 CALLS", COINS, lambda i, t: head(t), head), *[past(i) for i in range(5)]]
    two, _ = version_two(now); rules = [head("VERSION 2, BY RULE")]
    for k in ("catchup", "level", "lastmin"):
        xs = [t for t in two if t["rule"] == k]; m = sum(float(t["pnl"]) for t in xs)
        rules.append(f"  {k:<16}{sum(float(t['pnl']) > 0 for t in xs)} of {len(xs)} won   " + by_sign(m, money(m)))
    study = [head("LEARNERS LAST STUDIED"), *[f"  {c}  " + (when(dt.datetime.fromisoformat(fs[c]["hist"][-1]["trained"]).timestamp()) if fs[c]["hist"] else "not yet") for c in COINS]]
    try: st = json.load(open(LINK)); link = [head("GITHUB LINK"), "  " + str(st.get("note", "on"))[:WIDE - 2]]
    except (OSError, ValueError): link = [head("GITHUB LINK"), "  Not set up yet."]
    end = [dim("Up close: bots btc, bots eth, bots sol, bots near. Ctrl+C closes.")]; day, new, bars = today_part(now), latest_part(now), progress_part(now, fs)
    if width >= 3 * WIDE + 10: return side_by_side((name, when(now)), [[copy_part(now), current, last, study], [score, day, link], [bars, latest_part(now, 14), rules]], end, width, height)
    if width >= 2 * WIDE + 5: return side_by_side((name, when(now)), [[copy_part(now), current, score, study], [day, latest_part(now, 10), bars, last, rules, link]], end, width, height)
    return fit(top, [day, new, last, bars, rules, study, link], end, height, "bots once")


def locked(coin, s):
    """The learner's call the moment 5 minutes are left, the same one the last-5 list grades. It never changes after that."""
    k = calls.get(coin)
    if not k or k["window"] != s["ticker"]: k = calls[coin] = dict(window=s["ticker"], left=None, call=None)
    if k["call"] is None and k["left"] is not None and k["left"] > 300 >= s["left"] > 290 and s["learner"] is not None: k["call"] = call(s["learner"])
    if s["left"] > 300 or k["call"] is None: k["left"] = s["left"] if s["left"] > 300 else k["left"]
    return k["call"] or ("at 5:00" if s["left"] > 300 else "not seen")


def version_two(now):
    """(the version 2 bot's finished bets, a warning for its label if it isn't running)."""
    f = saved.setdefault("two", dict(at=-1e9))
    if not 0 <= now - f["at"] < 10: f.update(at=now, rows=rows(f"{HOME}/index15-data/index15_trades.csv"))
    done = [t for t in f["rows"] if t["kind"] == "bet" and t["status"] == "settled"]
    try: late = now - json.load(open(f"{HOME}/index15-data/raw/live.json"))["time"]
    except (OSError, ValueError, KeyError): return done, " (off?)"
    return done, " (off?)" if late > 30 else ""


def files_rain(now):
    f = saved.setdefault("rain", dict(at=-1e9))
    if not 0 <= now - f["at"] < 10: f.update(at=now, rows=rows(f"{HOME}/norain-data/norain_trades.csv"))
    return f["rows"]


if __name__ == "__main__":
    pick = [a.upper() for a in sys.argv[1:] if a.upper() in FULL]; show = (lambda *a: one_coin(pick[0], *a)) if pick else everything
    if "once" in sys.argv: print(show(time.time())); sys.exit()
    try:
        print("\033[?1049h\033[?25l\033[2J", end="")          # its own screen, no blinking cursor; your old screen comes back when you close it
        while True:
            w, h = shutil.get_terminal_size((80, 24)); size = (h,) if pick else (h, w)
            # redraw in place, so nothing blinks or jumps
            print("\033[H" + "\033[K\n".join(show(time.time(), *size).split("\n")[:h]) + "\033[K\033[J", end="", flush=True); time.sleep(1)
    except KeyboardInterrupt: pass
    finally: print("\033[?25h\033[?1049l", end="", flush=True)
    print("Closed. The bots are still running.")
