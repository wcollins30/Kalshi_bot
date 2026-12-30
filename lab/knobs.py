"""Every input and every setting we could give the bots, tried on past prices. Will asked for it on Dec 30, 2026, for the Dec 31 review. No bets, no effect on any bot.

Trying thousands of things makes some look good by luck, so the rules were fixed before the run:
  Search days  a rule must make a profit with t >= 2.5 by day, on 150+ bets (rain 80+).
  Proof days   later days it never saw: a profit with t >= 2 by day, on 75+ bets (rain 40+).
  Luck line    the same rules are replayed 40 times with made-up results where Kalshi's price at the moment of the bet is exactly right, so nothing real is there to find. If the real number of
               survivors is not above 38 of those 40 replays, the survivors are treated as luck.
  A survivor changes nothing in a running bot. The most it can earn is a watch-only paper test on new days from January.
Every price is 1 cent worse than the offer, after the taker fee, $10, one bet a market, held to the result. December's Catfish days are thrown away on load.
Three sweeps:
  A  inputs     Catfish's saved markets (162 series): each input alone, low or high fifth, buying YES, NO, the favorite or the underdog, per kind of market and all together; pairs of
                inputs on all markets; time of day, weekend; and the favorites rule's own settings. Search Aug-Oct, proof November.
  B  coin bots  9 coins' saved 15-minute prices: whose odds (learner or formula), with them or against them, edge needed, gap, price range, minutes left. Search first 60% of days, proof the rest.
  C  rain       side, price range, gap, hours before close, how busy, part of the country. Search Jul 15 - Oct 15, proof Oct 16 - Dec 3.
Known weakness: B's and C's days were used by earlier tests, so luck there is a bit more likely than the luck line says.
Fixed after the first run: in sweep A the made-up results used the price one minute before the bet, which made luck look too good there. Nothing real survived A, so its verdict is the same.
Usage: python lab/knobs.py  (needs trader_*.csv.gz in the current folder)"""
import datetime as dt, glob, itertools, os, sys, time
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H]; OUT = os.path.join(H, "out", "knobs.md"); SIMS = 40


class Sweep:
    """Rows are moments, sorted by time. A rule says at which moments it would buy, and which side; the first such moment of each market is the bet."""
    def __init__(s, market, day, bid, ask, mid, yes, study, need, seed=7, bid2=None, ask2=None):
        s.m = pd.factorize(market)[0]; s.day = pd.factorize(day, sort=True)[0]; s.study = np.asarray(study, bool); s.need = need; r = np.random.default_rng(seed); s.bid, s.ask, s.mid = bid, ask, mid
        s.fair = np.clip(mid if bid2 is None else (bid2 + ask2) / 2, .002, .998); Y = np.zeros(s.m.max() + 1, np.float32); Y[s.m] = yes; s.Y = Y; s.U = r.random((len(Y), SIMS)).astype(np.float32)
        s.n, s.c = [], []
        for p in ((ask if ask2 is None else ask2) + .01, 1 - (bid if bid2 is None else bid2) + .01):
            ok = p <= .995; n = np.where(ok, np.maximum(np.floor(10 / np.clip(p, .01, None) + 1e-9), 1), 0); s.n.append(n); s.c.append(np.where(ok, n * p + np.ceil(.07 * n * p * (1 - p) * 100 - 1e-9) / 100, 0))
        s.got, s.count = [], 0

    def part(s, i, side, keep):
        i, side = i[keep], side[keep]
        if not len(i): return 0, None, None, 0
        n = np.where(side == 0, s.n[0][i], s.n[1][i]); c = np.where(side == 0, s.c[0][i], s.c[1][i]); w = np.column_stack([s.Y[s.m[i]], s.U[s.m[i]] < s.fair[i][:, None]]).astype(np.float32); pnl = n[:, None] * np.where(side[:, None] == 0, w, 1 - w) - c[:, None]; tot = pnl.sum(0); o = np.argsort(s.day[i], kind="stable"); d = s.day[i][o]
        cut = np.flatnonzero(np.r_[True, d[1:] != d[:-1]]); k = np.diff(np.r_[cut, len(d)]); z = np.add.reduceat(pnl[o], cut, 0) - (tot / len(i)) * k[:, None]; return len(i), tot, tot / (np.sqrt((z ** 2).sum(0)) + 1e-9), c.sum()

    def score(s, mask, side):
        i = np.flatnonzero(mask); side = np.broadcast_to(side, s.m.shape)[i]; live = np.where(side == 0, s.n[0][i], s.n[1][i]) > 0; i, side = i[live], side[live]; _, f = np.unique(s.m[i], return_index=True); i, side = i[f], side[f]; st = s.study[i]; return s.part(i, side, st), s.part(i, side, ~st)

    def test(s, name, mask, side):
        s.count += 1; a, b = s.score(mask, side)
        if a[0] < s.need[0] or b[0] < s.need[1]: return
        found = (a[1] > 0) & (a[2] >= 2.5); s.got.append((name, a, b, found, found & (b[1] > 0) & (b[2] >= 2)))

    def report(s, title, now):
        F = np.array([g[3] for g in s.got]) if s.got else np.zeros((1, SIMS + 1), bool); P = np.array([g[4] for g in s.got]) if s.got else F; lk = np.sort(P[:, 1:].sum(0)); real = int(P[:, 0].sum()); beat = real > lk[int(SIMS * .95) - 1]
        d = lambda x: f"{'-' if x[1][0] < 0 else '+'}${abs(x[1][0]):,.0f} ({100 * x[1][0] / x[3]:+.1f}%), t {x[2][0]:+.1f}, {x[0]:,} bets" if x[0] else "no bets"
        L = [f"## {title}", "", f"{s.count:,} rules tried, {len(s.got):,} with enough bets.", "", "| | Really | By luck, usual | By luck, high end |", "|---|---|---|---|", f"| Looked good on the search days | {int(F[:, 0].sum())} | {np.median(F[:, 1:].sum(0)):.0f} | {np.sort(F[:, 1:].sum(0))[int(SIMS * .95) - 1]} |", f"| Also held up on the proof days | {real} | {np.median(lk):.0f} | {lk[int(SIMS * .95) - 1]} |", "",
             f"**{'MORE SURVIVORS THAN LUCK EXPLAINS: worth a watch-only test in January' if beat and real else 'NOT MORE THAN LUCK: change nothing'}.**", "", f"Share of all rules that made money on the proof days: {100 * np.mean([g[2][1][0] > 0 for g in s.got]) if s.got else 0:.0f}%.", "", "What the bots use today:", ""]
        for n, (m, sd) in now.items(): a, b = s.score(m, sd); L.append(f"- {n}: search {d(a)}; proof {d(b)}")
        best = sorted((g for g in s.got if g[4][0]), key=lambda g: -min(g[1][2][0], g[2][2][0] + .5)); L += ["", f"Survivors ({min(len(best), 25)} of {len(best)} shown, strongest first):" if best else "Survivors: none.", ""]
        if best: L += ["| Rule | Search days | Proof days |", "|---|---|---|"] + [f"| {g[0]} | {d(g[1])} | {d(g[2])} |" for g in best[:25]]
        top = sorted(s.got, key=lambda g: -g[1][2][0])[:5]; L += ["", "The five that looked best on the search days, and what happened next:", "", "| Rule | Search days | Proof days |", "|---|---|---|"] + [f"| {g[0]} | {d(g[1])} | {d(g[2])} |" for g in top] + [""]
        return L, dict(real=real, luck=int(lk[int(SIMS * .95) - 1]), beat=bool(beat and real))


# ---------------------------------------------------------------- A
WORDS = dict(mid="price", gap="buy-sell gap", left="time left", age="market age", vol_all="total volume", vol60="volume last hour", vol10="volume last 10 min", oi="open interest", m1="move last 1 min", m5="move last 5 min", m15="move last 15 min", m60="move last hour", m360="move last 6 hours",
             swing60="jumpiness last hour", hi60="drop from the hour's high", lo60="rise from the hour's low", gapavg="usual gap", trades="number of trades", buyshare="share of YES buying", buyshare10="share of YES buying, last 10 min", bigbuy="biggest YES buy", bigsell="biggest NO buy", lastside="side of the last trade", since="time since the last trade", press="buying pressure")


def inputs(d):
    d = d[(d.ask_next > d.bid_next) & (d.bid_next > 0) & (d.ask_next < 1)].sort_values(["t", "ticker"], kind="stable").reset_index(drop=True); first = d.groupby("event").day.transform("min"); d = d[~((d.day >= "2026-11-01") & (first < "2026-11-01"))].reset_index(drop=True); study = (d.day < "2026-11-01").to_numpy()
    mid = d.mid.to_numpy(); S = Sweep(d.ticker, d.day, d.bid.to_numpy(), d.ask.to_numpy(), mid, d.yes.to_numpy(), study, (150, 75), bid2=d.bid_next.to_numpy(), ask2=d.ask_next.to_numpy()); fav = np.where(mid >= .5, 0, 1); sides = {"buy YES": 0, "buy NO": 1, "buy the favorite": fav, "buy the underdog": 1 - fav}
    kinds = {"all markets": np.ones(len(d), bool), **{g: (d.group == g).to_numpy() for g in sorted(d.group.unique())}}; ends = {}
    for k, g in kinds.items():
        for f, w in WORDS.items():
            x = d[f].to_numpy(float); ref = x[g & study & ~np.isnan(x)]
            if len(ref) < 200: continue
            lo, hi = np.quantile(ref, [.2, .8])
            if lo == hi: continue
            for word, m in (("low", x <= lo), ("high", x >= hi)):
                if k == "all markets": ends[f, word] = m
                for sn, sd in sides.items(): S.test(f"{k}: {w} {word}, {sn}", g & m, sd)
        h, wk = d.hour.to_numpy(), d.weekday.to_numpy() >= 5
        for word, m in (("midnight-6am UTC", h < 6), ("6am-noon UTC", (h >= 6) & (h < 12)), ("noon-6pm UTC", (h >= 12) & (h < 18)), ("6pm-midnight UTC", h >= 18), ("weekend", wk), ("weekday", ~wk)):
            for sn, sd in sides.items(): S.test(f"{k}: {word}, {sn}", g & m, sd)
        p = np.maximum(mid, 1 - mid); left = d.left.to_numpy(float); q = np.nanquantile(left[g & study], [1 / 3, 2 / 3]) if (g & study).any() else (0, 0); gap = (d.ask - d.bid).to_numpy()
        for (a, b), c, (lw, lm) in itertools.product(((.7, .8), (.8, .9), (.9, .95), (.95, .98), (.7, .98)), (.01, .02, .05), (("any time", left > -9e9), ("early", left >= q[1]), ("middle", (left > q[0]) & (left < q[1])), ("late", left <= q[0]))): S.test(f"{k}: favorite {a * 100:.0f}-{b * 100:.0f}c, gap {c * 100:.0f}c or less, {lw}", g & (p >= a) & (p <= b) & (gap <= c + 1e-9) & lm, fav)
    for (a, x), (b, y) in itertools.combinations(ends.items(), 2):
        if a[0] != b[0]:
            for sn, sd in sides.items(): S.test(f"all markets: {WORDS[a[0]]} {a[1]} and {WORDS[b[0]]} {b[1]}, {sn}", x & y, sd)
    return S.report("A. Every input, on every kind of market", {"Favorites 70-98c, gap 5c or less": ((np.maximum(mid, 1 - mid) >= .7) & (np.maximum(mid, 1 - mid) <= .98) & ((d.ask - d.bid) <= .05 + 1e-9).to_numpy(), fav)})


# ---------------------------------------------------------------- B
def coins(data=None, first=None):
    import round3 as R3; C = R3.C; names = ["BTC", "ETH", "SOL", *R3.QUIET]
    if data is None:
        from concurrent.futures import ThreadPoolExecutor
        end = int(time.time() // 3600) * 3600; first = end - 205 * 86400
        def job(c):
            try: return c, R3.load(c, first, end)
            except (SystemExit, ValueError, IndexError) as ex: print("skipped", c, ex, flush=True); return c, None
        with ThreadPoolExecutor(3) as ex: data = {c: x for c, x in ex.map(job, names) if x is not None}
    rows = []
    for c in [c for c in names if c in data]:
        R, p = R3.quiet(first, c, data)                       # the learner, always trained on earlier days only
        T = C.table(first, c, data); K, Q = R3.join(T, C.quotes(c)); wv = np.zeros(C.move_inputs(K[:1], False).shape[1]); wv[1:6] = .2, .3, .3, .1, .1; X = C.odds_inputs(K, wv, False, False); f = dict(zip(zip(Q["open"].astype(int), Q["mark"].astype(int)), C.sig(X[:, 1])))
        if len(p): rows.append(pd.DataFrame(dict(coin=c, open=R["open"].astype(int), mark=R["mark"].astype(int), yes=R["y"].astype(int), bid=R["bid"], ask=R["ask"], learner=p, formula=[f[k] for k in zip(R["open"].astype(int), R["mark"].astype(int))])))
        print(c, len(p), "moments", flush=True)
    d = pd.concat(rows); d = d[(d.ask > d.bid) & (d.bid > 0) & (d.ask < 1)].assign(t=lambda x: x.open + 900 - 60 * x.mark).sort_values(["t", "coin"], kind="stable").reset_index(drop=True); day = d.open // 86400; days = np.sort(day.unique()); cut = days[int(len(days) * .6)]
    b, a = d.bid.to_numpy(), d.ask.to_numpy(); S = Sweep(d.coin + d.open.astype(str), day, b, a, (a + b) / 2, d.yes.to_numpy(), day < cut, (150, 75)); fee = lambda p: .07 * p * (1 - p); sets = {"BTC, ETH and SOL": d.coin.isin(["BTC", "ETH", "SOL"]).to_numpy(), "the six quiet coins": (~d.coin.isin(["BTC", "ETH", "SOL"])).to_numpy(), **{c: (d.coin == c).to_numpy() for c in d.coin.unique()}}
    edge = {}
    for who in ("learner", "formula"): q = d[who].to_numpy(); e = np.stack([q - a - fee(a), b - q - fee(1 - b)]); edge[who] = (e.max(0), e.argmax(0))
    mk = d.mark.to_numpy(); gap = a - b
    for (cn, cm), who, way, need, g, (lo, hi), (wn, w0, w1) in itertools.product(sets.items(), ("learner", "formula"), ("with", "against"), (0, .02, .03, .05, .07, .1, .15), (.01, .02, .05), ((.05, .95), (.05, .35), (.35, .65), (.65, .95)), (("any time", 1, 14), ("9-14 min left", 9, 14), ("4-8 min left", 4, 8), ("1-3 min left", 1, 3))):
        e, sd = edge[who]; sd = sd if way == "with" else 1 - sd; p = np.where(sd == 0, a, 1 - b); S.test(f"{cn}: {way} the {who}'s odds, {need * 100:.0f}+ points, gap {g * 100:.0f}c or less, {lo * 100:.0f}-{hi * 100:.0f}c, {wn}", cm & (e >= need) & (gap <= g + 1e-9) & (p >= lo) & (p <= hi) & (mk >= w0) & (mk <= w1), sd)
    now = {f"{n}": (sets[c] & (edge[w][0] >= .05) & (gap <= g + 1e-9) & (np.where(edge[w][1] == 0, a, 1 - b) >= .05) & (np.where(edge[w][1] == 0, a, 1 - b) <= .95), edge[w][1]) for n, c, w, g in (("BTC, ETH and SOL bots (formula, 5+ points, gap 3c)", "BTC, ETH and SOL", "formula", .03), ("their learners, same rule as NEAR", "BTC, ETH and SOL", "learner", .05), *([("NEAR bot (learner, 5+ points, gap 5c)", "NEAR", "learner", .05)] if "NEAR" in sets else []))}
    return S.report("B. Every setting on the coin bots", now)


# ---------------------------------------------------------------- C
WEST, SOUTH, NORTH = "ABQ DEN LAX LV NAPA PHX SAN SEA SFO SLC".split(), "ATL AUS CLL CLT DAL HOU LEX MIA NOLA OKC ORL SATX SDF TPA WPB".split(), "BOS DC EWR NYC PHIL PIT PVD TTN".split()


def rain(q=None):
    if q is None: q = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(os.path.join(H, "..", "scanner", "out", "rain_quotes_*.csv")))]).drop_duplicates("ticker")
    q = q[q.result.isin(["yes", "no"])]; d = pd.concat([pd.DataFrame(dict(ticker=q.ticker, city=q.city, day=q.day, h=h, bid=q[f"bid{h}"], ask=q[f"ask{h}"], vol=q[f"vol{h}"], yes=(q.result == "yes").astype(int), t=q.close - h * 3600)) for h in (24, 18, 12, 6)]).dropna(); d = d[(d.ask > d.bid) & (d.bid > 0) & (d.ask < 1)].sort_values(["t", "ticker"], kind="stable").reset_index(drop=True)
    b, a, h, v = d.bid.to_numpy(), d.ask.to_numpy(), d.h.to_numpy(), d.vol.to_numpy(); study = (d.day <= "2026-10-15").to_numpy(); S = Sweep(d.ticker, d.day, b, a, (a + b) / 2, d.yes.to_numpy(), study, (80, 40)); mv = np.median(v[study]); one = np.ones(len(d), bool); gap = a - b
    where = {"everywhere": one, "West": d.city.isin(WEST).to_numpy(), "South": d.city.isin(SOUTH).to_numpy(), "Northeast": d.city.isin(NORTH).to_numpy(), "Midwest": (~d.city.isin(WEST + SOUTH + NORTH)).to_numpy()}
    for (sn, sd, p), lo, hi, g, (hn, hm), (vn, vm), (wn, wm) in itertools.product((("no rain", 1, 1 - b), ("rain", 0, a)), (.05, .3, .5, .6, .7, .8, .9), (.3, .5, .7, .8, .9, .95, .98), (.01, .02, .03, .05), (("24h before", h == 24), ("18h before", h == 18), ("12h before", h == 12), ("6h before", h == 6), ("first chance", one)), (("any volume", one), ("busy", v > mv), ("quiet", v <= mv)), where.items()):
        if hi > lo: S.test(f"\"{sn}\" {lo * 100:.0f}-{hi * 100:.0f}c, gap {g * 100:.0f}c or less, {hn}, {vn}, {wn}", (p >= lo - 1e-9) & (p <= hi + 1e-9) & (gap <= g + 1e-9) & hm & vm & wm, sd)
    n = 1 - b; return S.report("C. Every setting on the rain bets", {"No-rain bot (70-98c, gap 1c, 24h before)": ((n >= .7 - 1e-9) & (n <= .98 + 1e-9) & (gap <= .01 + 1e-9) & (h == 24), 1), "The original bot's rule (either side 70-98c, gap 5c), 24h before": ((np.maximum(a, n) >= .7) & (np.maximum(a, n) <= .98) & (gap <= .05 + 1e-9) & (h == 24), np.where(a >= n, 0, 1))})


def main():
    L = ["# Every input and setting, tried on past prices", "", f"Run {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC for the Dec 31 review. Fake money, $10 a bet, 1 cent worse than the offer, after fees.", ""]; sums = []
    d = pd.concat([pd.read_csv(f) for f in sorted(glob.glob("trader_*.csv.gz"))], ignore_index=True).drop_duplicates(["ticker", "t"]); d = d[d.day < "2026-12-01"]; assert len(d) > 100000
    for name, job in (("A", lambda: inputs(d)), ("C", rain), ("B", coins)):
        t = time.time()
        try: x, s = job(); sums.append((name, x)); print("\n".join(x), f"\n{name}: {time.time() - t:.0f}s", s, flush=True)
        except Exception as ex: import traceback; traceback.print_exc(); sums.append((name, [f"## {name}. DID NOT RUN: {type(ex).__name__} {str(ex)[:200]}", ""]))
        open(OUT, "w").write("\n".join(L + [y for _, x in sorted(sums) for y in x]) + "\n")


if __name__ == "__main__": main()
