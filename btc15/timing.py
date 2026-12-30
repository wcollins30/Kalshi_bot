"""Who moves first, Kalshi or the coin? Reads the seconds the first three coin bots already save and writes timing.md. Bets nothing.

For each coin, minutes 2 to 13 of every window, while Kalshi is between 10 and 90 cents:
  Lead   one-second changes in Kalshi's price against one-second changes in each coin price, shifted up to 8 seconds either way.
         The shift with the strongest match says who is first and by about how many seconds.
  Jumps  after the coin makes a big one-second move, how many cents Kalshi moves at once and over the next seconds: what is left to catch.
         And after Kalshi moves 3+ cents in a second, how far the coin has already gone and still goes.
  Replay the version 2 "catchup" rule on these slower prices (rule fixed before this was ever run): Kalshi 10 seconds ago, moved by our
         odds since; 3+ points after fees; $10; filled only if the price is still there a second later."""
import collections, csv, glob, gzip, math, os, sys, time
import btc15_bot as B, index_bot as I

HOME = os.environ.get("BOTS_HOME", "/home/bot"); OUT = I.DATA; DAYS = 3; SHIFT = 8; AFTER = (0, 1, 2, 3, 5, 10)
SOURCES = ("coinbase", "bitstamp", "index_est")


def num(x):
    try: return float(x)
    except (TypeError, ValueError): return None


def windows(coin):
    """One list of seconds per market, a market at a time so memory stays small."""
    for path in sorted(glob.glob(f"{HOME}/{coin.lower()}15-data/raw/*.csv.gz"))[-DAYS:]:
        part, name = [], None
        try:
            with gzip.open(path, "rt", newline="") as fh:
                for r in csv.DictReader(fh):
                    if r["ticker"] != name:
                        if part: yield name, part
                        part, name = [], r["ticker"]
                    part.append((num(r["time"]), num(r["secs_left"]), {k: num(r[k]) for k in SOURCES}, num(r["model"]), num(r["yes_bid"]), num(r["yes_bid_qty"]), num(r["yes_ask"]), num(r["yes_ask_qty"])))
        except (EOFError, OSError, ValueError): pass                                # still being written
        if part: yield name, part


def results(coin):
    out = {}
    for f in glob.glob(f"{HOME}/{coin.lower()}15-data/checks/*.csv"):
        with open(f, newline="") as fh:
            for r in csv.DictReader(fh): out[r["ticker"]] = r["result"]
    return out


def study(coin):
    pair = {s: [[0.0] * 3 for _ in range(2 * SHIFT + 1)] for s in SOURCES}; jump = {s: [0, [0.0] * len(AFTER)] for s in SOURCES}; back = [0, 0.0, 0.0, 0.0]; bets = []; res = results(coin); n = 0
    for name, w in windows(coin):
        n += 1; mid = [(r[4] + r[6]) / 2 if r[4] is not None and r[6] is not None else None for r in w]
        good = [0 < i and 120 <= w[i][1] <= 780 and w[i][0] - w[i - 1][0] < 1.8 and None not in (mid[i], mid[i - 1]) and 0.1 <= mid[i - 1] <= 0.9 for i in range(len(w))]
        for s in SOURCES:
            p = [r[2][s] for r in w]; dx = [None if not i or not p[i] or not p[i - 1] or w[i][0] - w[i - 1][0] >= 1.8 else math.log(p[i] / p[i - 1]) for i in range(len(w))]
            real = [d * d for d in dx if d is not None]
            if len(real) < 200: continue
            sd = math.sqrt(sum(real) / len(real)) or 1e-12
            for i, ok in enumerate(good):
                if not ok: continue
                dm = mid[i] - mid[i - 1]
                for k in range(-SHIFT, SHIFT + 1):                                   # k > 0: the coin's move came k seconds AFTER Kalshi's
                    if 0 <= i + k < len(w) and dx[i + k] is not None: d = dx[i + k] / sd; a = pair[s][k + SHIFT]; a[0] += dm * d; a[1] += dm * dm; a[2] += d * d
                if dx[i] is not None and abs(dx[i]) >= 3 * sd and i + AFTER[-1] < len(w) and all(mid[i + a] is not None for a in AFTER):
                    sign = 1 if dx[i] > 0 else -1; jump[s][0] += 1
                    for q, a in enumerate(AFTER): jump[s][1][q] += 100 * sign * (mid[i + a] - mid[i - 1])
                if s == "coinbase" and abs(dm) >= 0.03 and i >= 6 and i + 5 < len(w) and None not in (p[i - 6], p[i - 1], p[i], p[i + 5]) and 0 not in (p[i - 6], p[i - 1], p[i]):
                    sign = 1 if dm > 0 else -1; back[0] += 1; back[1] += sign * math.log(p[i - 1] / p[i - 6]) / sd; back[2] += sign * math.log(p[i] / p[i - 1]) / sd; back[3] += sign * math.log(p[i + 5] / p[i]) / sd
        if res.get(name) in ("yes", "no"):
            b = replay(w, res[name] == "yes")
            if b: bets.append((name, *b))
    return n, pair, jump, back, bets


def replay(w, yes):
    past = collections.deque(); book = lambda r: (r[4], r[5], r[6], r[7]) if None not in r[4:] else None
    for i, r in enumerate(w[:-1]):
        t, left, p, b = r[0], r[1], r[3], book(r)
        if p is None or b is None: continue
        while past and t - past[0][0] > I.ANCHOR + 1.5: past.popleft()
        if past and t - past[0][0] >= I.ANCHOR - 1.5:
            bet = I.pick("catchup", I.sigmoid(I.logit(past[0][1]) + I.logit(p) - I.logit(past[0][2])), b, left); nb = book(w[i + 1])
            if bet and nb and w[i + 1][0] - t < 3:
                price, q = (nb[2], nb[3]) if bet[0] == "YES" else (round(1 - nb[0], 4), nb[1]); c = B.contracts_for(price)
                if price <= bet[1] + 1e-9 and q >= c: won = (bet[0] == "YES") == yes; fee = B.taker_fee(c, price); k = next((x for x in w[i + 2:] if x[0] - w[i + 1][0] >= I.LATER), None); v = None if k is None or None in k[4:] else (k[4] + k[6]) / 2; return won, c * ((1 - price) if won else -price) - fee, c * price + fee, None if v is None else 100 * ((v if bet[0] == "YES" else 1 - v) - price - fee / c)
        if b[2] - b[0] <= I.RULES["catchup"]["gap"] + 1e-9: past.append((t, (b[0] + b[2]) / 2, p))
    return None


def main():
    L = ["# Who moves first?", "", f"Written {B.iso(time.time())[:16]} UTC from the last {DAYS} days of saved seconds. We look about once a second, so differences under a second can't be seen here.", ""]; every = collections.defaultdict(float); gains = collections.defaultdict(list); total = [0, 0, 0.0, 0.0]
    for coin in I.COINS:
        n, pair, jump, back, bets = study(coin); L += [f"## {coin}: {n} windows", ""]
        if n < 4: L += ["Not enough yet.", ""]; continue
        L += ["Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:", "", "| | " + " | ".join(f"{k:+d}s" if k else "same" for k in range(-5, 6)) + " | strongest |", "|---" * 13 + "|"]
        for s in SOURCES:
            c = [a[0] / math.sqrt(a[1] * a[2]) if a[1] * a[2] > 0 else 0 for a in pair[s]]; best = max(range(len(c)), key=lambda i: c[i]) - SHIFT
            L.append(f"| {s} | " + " | ".join(f"{c[k + SHIFT]:.2f}" for k in range(-5, 6)) + f" | {'same second' if not best else f'Kalshi first by {best}s' if best > 0 else f'coin first by {-best}s'} |")
        L += ["", "Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):", ""]
        L += [f"- {s}: " + (", ".join(f"{v / jump[s][0]:+.1f}" for v in jump[s][1]) + f" ({jump[s][0]} jumps)" if jump[s][0] else "none") for s in SOURCES]
        if back[0]: L += ["", f"When Kalshi moves 3+ cents in a second ({back[0]} times), Coinbase's move that way, in normal one-second moves: {back[1] / back[0]:+.1f} in the 5 seconds before, {back[2] / back[0]:+.1f} in the same second, {back[3] / back[0]:+.1f} in the 5 seconds after."]
        pnl, cost = sum(b[2] for b in bets), sum(b[3] for b in bets); L += ["", f"Catch-up rule replayed: {len(bets)} bets, {sum(b[1] for b in bets)} won, {'-' if pnl < 0 else ''}${abs(pnl):,.2f}" + (f" ({100 * pnl / cost:+.1f}%)." if cost else "."), ""]
        for b in bets:
            every[b[0].split("-")[1]] += b[2]
            if b[4] is not None: gains[b[0].split("-")[1]].append(b[4])
        total = [total[0] + len(bets), total[1] + sum(b[1] for b in bets), total[2] + pnl, total[3] + cost]
    t = I.t_of(list(every.values())); g = [sum(v) / len(v) for v in gains.values()]
    if total[0]: L += [f"All coins, catch-up replay: {total[0]} bets, {total[1]} won, {'-' if total[2] < 0 else ''}${abs(total[2]):,.2f} ({100 * total[2] / total[3]:+.1f}%), t {t:+.1f} counting each window once. Gain 15 seconds later, after fees: " + (f"{sum(g) / len(g):+.1f} cents, t {I.t_of(g):+.1f}" if g else "none") + ". A replay on slow prices, not the live test."]
    B.write_safely(os.path.join(OUT, "timing.md"), "\n".join(L) + "\n")


if __name__ == "__main__":
    main()
