"""What are the 12 copied Polymarket wallets actually doing? A description of past trades. No bets, no keys, no effect on any bot.

Set Dec 30, 2026, before any of it was pulled:
  Days      Dec 1-14, 2026 only. Dec 15-28 stays unopened: whatever idea comes out of this gets ONE test there, with its rule written first.
  Trades    everything for wallets under 10,000 trades a day; for the two faster ones, the same 4 hours of each day (2, 8, 14, 20 UTC).
  Profit    each trade is valued against the market's final result: a 40c buy that wins made 60c a share. Fee taken off when they took an offer.
            Adding these up gives the wallet's profit on those trades, and shows which KIND of trade it came from.
  Cuts      kind of market, waiting (maker) or taking, price, time before the market closed, buying both sides of one market.
  A cut is worth a test only with 200+ markets and t >= 3 counted by market. With this many cuts, some will look good by luck."""
import datetime as dt, math, os, re, sys, time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "norain"))
import copy_bot as C

A, Z = (int(dt.datetime(2026, 12, d, tzinfo=dt.timezone.utc).timestamp()) for d in (1, 15)); FAST = {"vtcchampion52", "dangerously"}
KINDS = [("coin 5-15 min", r"updown-(5|15)m|up-or-down.*\d(am|pm)|updown"), ("coin other", r"bitcoin|btc|ethereum|\beth\b|solana|\bxrp\b|crypto|doge"),
         ("esports", r"^(cs2|lol|dota2|val|codmw|mlbb|ow|r6siege)-|counter-strike"), ("tennis", r"^(atp|wta|itf|tennis)-"), ("us sports", r"^(nfl|nba|cbb|cfb|nhl|mlb|wnba|cwbb|ncaa\w*)-|super-bowl"),
         ("weather", r"temperature|rain|snow|weather"), ("politics", r"trump|election|president|senate|congress|nominee|minister|fed-|shutdown"), ("other sports", r"^[a-z0-9]{2,6}-[a-z0-9]+-[a-z0-9]+-20\d\d-|-vs-|win-on-20")]


def kind(slug):
    for k, r in KINDS:
        if re.search(r, slug or ""): return k
    return "other"


def pull(w, a, z, takers):
    out, cur = [], None
    while True:
        r = C.get(C.API + "/trades", {"user": w, "limit": 1000, "start": a, "end": z, "taker_only": "true" if takers else "false", **({"cursor": cur} if cur else {})}, tries=6) or {}
        out += r.get("data") or []; g = r.get("pagination") or {}; cur = g.get("next_cursor")
        if not cur or not g.get("has_more"): return out


def key(t): return t["transaction_hash"], t["token_id"], t["side"], t["size"], t["price"]


def trades(job):
    w, a, z = job; tk = {key(t) for t in pull(w, a, z, True)}
    return [dict(w=C.WALLETS[w][0], ts=t["timestamp"], c=t["condition_id"].lower(), tok=str(t["token_id"]), buy=t["side"] == "BUY", n=float(t["size"]), p=float(t["price"]), kind=kind(t.get("slug")), take=key(t) in tk) for t in pull(w, a, z, False)]


def when(s):
    try: return dt.datetime.fromisoformat(re.sub(r"\+00$", "+00:00", str(s).replace("Z", "+00:00").replace(" ", "T"))).timestamp()
    except ValueError: return None


def value(T):
    """Adds the final value, the profit after fees and the hours before close. Drops markets without a clean result."""
    M = {}
    for closed in ("true",):
        with ThreadPoolExecutor(4) as ex:
            for d in ex.map(lambda c: C.details(c, closed), C.chunks({t["c"] for t in T}, 100)): M.update(d)
    out = []
    for t in T:
        m = M.get(t["c"])
        if not m: continue
        try: pr = [float(v) for v in C.listed(m.get("outcomePrices"))]
        except (TypeError, ValueError): continue
        tk = [str(x) for x in C.listed(m.get("clobTokenIds"))]
        if len(pr) != 2 or t["tok"] not in tk or not (max(pr) > 0.99 or abs(pr[0] - 0.5) < 1e-6): continue
        v = round(pr[tk.index(t["tok"])], 1); r = (m.get("feeSchedule") or {}).get("rate"); fee = t["n"] * (0.05 if r is None else float(r)) * t["p"] * (1 - t["p"]) if t["take"] and m.get("feesEnabled") is not False else 0
        end = when(m.get("closedTime") or m.get("endDate")); t.update(usd=t["n"] * t["p"], pnl=t["n"] * (v - t["p"]) * (1 if t["buy"] else -1) - fee, hrs=None if end is None else (end - t["ts"]) / 3600, side=t["tok"] == tk[0]); out.append(t)
    return out


def stat(xs):
    """dollars, profit, profit per dollar, t counted by market, markets"""
    u = sum(x["usd"] for x in xs); p = sum(x["pnl"] for x in xs); by = defaultdict(lambda: [0.0, 0.0])
    for x in xs: by[x["c"]][0] += x["pnl"]; by[x["c"]][1] += x["usd"]
    r = p / u if u else 0; se = math.sqrt(sum((a - r * b) ** 2 for a, b in by.values())); return u, p, r, r * u / se if se else 0, len(by)


def table(name, groups, floor=1):
    L = [f"| {name} | Trades | $ traded | Profit ($) | Per $ | Markets | t |", "|---|---|---|---|---|---|---|"]
    for g, xs in groups:
        if len(xs) < floor: continue
        u, p, r, t, m = stat(xs); L.append(f"| {g} | {len(xs):,} | {u:,.0f} | {p:+,.0f} | {100 * r:+.1f}% | {m:,} | {t:+.1f}{' ←' if t >= 3 and m >= 200 else ''} |")
    return L + [""]


def group(xs, f):
    d = defaultdict(list)
    for x in xs: d[f(x)].append(x)
    return d


def price(x): return next(f"{a}-{b}c" for a, b in ((0, 5), (5, 20), (20, 40), (40, 60), (60, 80), (80, 95), (95, 100)) if 100 * x["p"] <= b)
def left(x):
    h = x["hrs"]; return "unknown" if h is None else next((n for n, z in (("a. last minute", 1 / 60), ("b. 1-5 min", 5 / 60), ("c. 5-60 min", 1), ("d. 1-6 hours", 6), ("e. 6-24 hours", 24), ("f. 1-7 days", 168)) if h <= z), "g. over a week")
def way(x): return "takes offers" if x["take"] else "waits (maker)"


def pairs(xs):
    """Markets where the wallet bought both sides: how many, and what a matched pair cost on average (under $1.00 is locked-in profit)."""
    by = defaultdict(lambda: [[0.0, 0.0], [0.0, 0.0]])
    for x in xs:
        if x["buy"]: s = by[x["c"]][0 if x["side"] else 1]; s[0] += x["n"]; s[1] += x["usd"]
    both = [(min(a[0], b[0]), a[1] / a[0] + b[1] / b[0]) for a, b in by.values() if a[0] and b[0]]; n = sum(k for k, _ in both)
    return (100 * len(both) / max(len(by), 1), sum(k * q for k, q in both) / n if n else None, 200 * n / max(sum(a[0] + b[0] for a, b in by.values()), 1e-9))


def report(T, pulled):
    L = ["# What the 12 copied wallets do", "", f"Run {time.strftime('%Y-%m-%d %H:%M', time.gmtime())} UTC. Dec 1-14, 2026. {len(T):,} of {pulled:,} trades had a clean result. Description only: Dec 15-28 has not been looked at.",
         "Profit = each trade against the final result, fee taken off when they took an offer. ← marks t of 3+ on 200+ markets.", "", "## All 12 together (every dollar counts the same, so big wallets dominate)", ""]
    by = lambda f, xs=T: sorted(group(xs, f).items()); L += table("Kind of market", by(lambda x: x["kind"])) + table("How", by(way)) + table("Kind and how", by(lambda x: f"{x['kind']}, {way(x)}"), 200) + table("Time before close", by(left)) + table("Price, buys", by(price, [x for x in T if x["buy"]])) + table("Buy or sell", by(lambda x: "buys" if x["buy"] else "sells"))
    L += ["## Wallet by wallet", ""] + table("Wallet", by(lambda x: x["w"]))
    L += ["| Wallet | Mostly trades | Waits for others | Sells | Usual size | Usual time before close | Buys both sides in | Pair cost | Shares in pairs |", "|---|---|---|---|---|---|---|---|---|"]; W = group(T, lambda x: x["w"])
    for w, xs in sorted(W.items()):
        u = sum(x["usd"] for x in xs) or 1; top = sorted(((sum(x["usd"] for x in v) / u, k) for k, v in group(xs, lambda x: x["kind"]).items()), reverse=True)[:2]; h = sorted(x["hrs"] for x in xs if x["hrs"] is not None); m = h[len(h) // 2] if h else 0; b, q, sh = pairs(xs)
        L.append(f"| {w} | {', '.join(f'{k} {100 * s:.0f}%' for s, k in top)} | {100 * sum(x['usd'] for x in xs if not x['take']) / u:.0f}% | {100 * sum(x['usd'] for x in xs if not x['buy']) / u:.0f}% | ${sorted(x['usd'] for x in xs)[len(xs) // 2]:,.0f} | {f'{m * 60:.0f} min' if m < 1 else f'{m:.0f} hours' if m < 48 else f'{m / 24:.0f} days'} | {b:.0f}% of markets | {'--' if q is None else f'{100 * q:.1f}c'} | {sh:.0f}% |")
    L.append("")
    for w, xs in sorted(W.items()): L += [f"### {w}", ""] + table("Kind, how, time before close", sorted(group(xs, lambda x: f"{x['kind']}, {way(x)}, {left(x)[3:]}").items(), key=lambda g: -sum(x["usd"] for x in g[1]))[:8])
    return "\n".join(L) + "\n"


def main():
    jobs = []
    for w, (n, _) in C.WALLETS.items():
        for d in range(A, Z, 86400): jobs += [(w, d + h * 3600, d + h * 3600 + 3599) for h in (2, 8, 14, 20)] if n in FAST else [(w, d, d + 86399)]
    T, bad = [], 0
    def safe(j):
        try: return trades(j)
        except C.Slow as e: print("failed:", C.WALLETS[j[0]][0], e, flush=True)
    with ThreadPoolExecutor(4) as ex:
        for i, r in enumerate(ex.map(safe, jobs)):
            bad += r is None; T += r or []
            if i % 20 == 0: print(f"  {i} of {len(jobs)} parts, {len(T):,} trades, {bad} failed", flush=True)
    if bad > 0.05 * len(jobs) or len(T) < 5000: raise SystemExit("Not written: too much of the data failed to arrive")
    text = report(value(T), len(T)) + f"\n{bad} of {len(jobs)} parts failed to download.\n"; os.makedirs(os.path.join(H, "out"), exist_ok=True); open(os.path.join(H, "out", "wallets.md"), "w").write(text); print(text)


if __name__ == "__main__": main()
