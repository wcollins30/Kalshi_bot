"""The money learner, version 1: no strategy given, only a goal. Past data only. No bets, no effect on any bot. Will asked for it on Dec 30, 2026.

Everything below was fixed before any of its data was downloaded:
  Goal      the most profit after fees. At each moment it may buy YES, buy NO or pass. Nobody tells it when or why.
  Data fix  Dec 30, before anything was learned or scored: the first download was too thin, see trader_data.py. Nothing below changed.
  Sees      Kalshi only: the price and gap, how they moved, volume, open interest, the last 200 trades (sizes, who was buying), time left by the
            schedule, time of day, kind of market. Up to 14 of the busiest repeating series from every category and rhythm (42 for sports).
  Trades    at the prices really on offer one minute after it looks, taker fee, $10, held to the result. One bet a market, three an event at most.
  Two kinds of learner compete: a set of neural networks trained directly on dollars won and lost, and boosted trees that start from Kalshi's price and
            look for when it is wrong. Each picks how sure it must be before betting.
  Study     Aug 1 - Oct 31. Practice exam: November, which picks the learner and how sure it must be. It then studies Aug-Nov.
  THE TEST  Dec 1-28, one try, winner only, paying 1 cent more than the offer.
  PASS      500+ bets and a profit with t >= 2.5 by day. A pass earns a live paper bot. No tuning on December, no second try on those days.
  Not in it yet: the full order books (what the $99 buys). Selling early. Both are for version 2.
Usage: python lab/trader.py  (reads trader_*.csv.gz in the current folder)"""
import datetime as dt, glob, math, os, sys
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from trader_data import NUMS
OUT = os.path.join(H, "out", "trader.md"); STUDY, EXAM = "2026-11-01", "2026-12-01"; SURE = (0.0, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0, 1.5)   # dollars of expected profit per $10 bet


def money(p, won, worse=0.0):
    """Profit on a $10 bet at price p."""
    p = np.asarray(p, float) + worse; n = np.maximum(np.floor(10 / np.clip(p, 0.01, None) + 1e-9), 1); fee = np.ceil(0.07 * n * p * (1 - p) * 100 - 1e-9) / 100
    return np.where((p > 0) & (p < 1), n * won - n * p - fee, -1e3), n * p + fee


def prepare(d):
    d = d[(d.ask_next > d.bid_next) & (d.bid_next > 0) & (d.ask_next < 1)].reset_index(drop=True)
    d["py"], _ = money(d.ask_next, d.yes); d["pn"], _ = money(1 - d.bid_next, 1 - d.yes); return d


def table(d, groups):
    G = np.stack([(d.group == g).to_numpy(float) for g in groups], 1); X = d[NUMS].to_numpy(float); return X, G


# ---------- learner 1: networks trained on dollars
def networks(tr, va, groups, epochs=None, seeds=5):
    """Returns (function giving expected dollars for YES and NO, epochs used)."""
    import torch; from torch import nn
    torch.set_num_threads(os.cpu_count()); X, G = table(tr, groups); mu, sd = np.nanmean(X, 0), np.nanstd(X, 0) + 1e-6
    def prep(d): x, g = table(d, groups); z = np.clip((x - mu) / sd, -6, 6); return torch.tensor(np.hstack([np.nan_to_num(z), np.isnan(x), g]), dtype=torch.float32)
    pay = lambda d: torch.tensor(np.stack([d.py, d.pn], 1) / 10, dtype=torch.float32); A, Y = prep(tr), pay(tr); B, V = (prep(va), pay(va)) if va is not None else (None, None); w = torch.tensor(weights(tr), dtype=torch.float32); nets, used = [], []
    for s in range(seeds):
        torch.manual_seed(s); net = nn.Sequential(nn.Linear(A.shape[1], 192), nn.SiLU(), nn.Dropout(.2), nn.Linear(192, 96), nn.SiLU(), nn.Dropout(.2), nn.Linear(96, 5)); opt = torch.optim.AdamW(net.parameters(), 1e-3, weight_decay=.05); best = (-1e9, 0, None)
        def loss(o, y, k):
            act = torch.softmax(o[:, :3], 1); gain = (act[:, 1:] * y).sum(1); guess = ((o[:, 3:] - y) ** 2).mean(1)      # dollars from acting, plus learning what each bet is worth
            return (k * (-gain + 0.5 * guess)).sum() / k.sum()
        for e in range(epochs[s] if epochs else 25):
            net.train(); order = torch.randperm(len(A))
            for i in range(0, len(A), 1024): j = order[i:i + 1024]; opt.zero_grad(); loss(net(A[j]), Y[j], w[j]).backward(); opt.step()
            if not epochs:
                net.eval()
                with torch.no_grad(): v = -loss(net(B), V, torch.ones(len(B))).item()
                if v > best[0]: best = (v, e + 1, {k: x.clone() for k, x in net.state_dict().items()})
                elif e + 1 - best[1] >= 5: break
        if not epochs: net.load_state_dict(best[2]); used.append(best[1])
        nets.append(net.eval())
    def predict(d):
        with torch.no_grad(): return 10 * np.mean([net(prep(d))[:, 3:].numpy() * (torch.softmax(net(prep(d))[:, :3], 1)[:, 1:] > .2).numpy() for net in nets], 0)
    return predict, epochs or used


# ---------- learner 2: trees that start from Kalshi's price
def trees(tr, va, groups, rounds=None):
    import lightgbm as lgb
    logit = lambda p: np.log(p / (1 - p)); pack = lambda d: np.hstack(table(d, groups)); P = dict(objective="binary", learning_rate=.02, num_leaves=31, min_data_in_leaf=400, feature_fraction=.5, bagging_fraction=.7, bagging_freq=1, lambda_l2=30, verbosity=-1)
    ds = lambda d, ref=None: lgb.Dataset(pack(d), d.yes, weight=weights(d), init_score=logit(d.mid.to_numpy()), reference=ref); a = ds(tr)
    if rounds is None: m = lgb.train({**P, "seed": 1}, a, 3000, valid_sets=[ds(va, a)], callbacks=[lgb.early_stopping(100, verbose=False)]); rounds = max(m.best_iteration, 1)
    ms = [lgb.train({**P, "seed": k}, ds(tr), rounds) for k in (1, 2, 3)]
    def predict(d):
        q = 1 / (1 + np.exp(-(logit(d.mid.to_numpy()) + np.mean([m.predict(pack(d), raw_score=True) for m in ms], 0)))); out = []
        for p, w in ((d.ask, q), (1 - d.bid, 1 - q)): hit, _ = money(p, 1.0); miss, _ = money(p, 0.0); out.append(w * hit + (1 - w) * miss)
        return np.stack(out, 1)
    return predict, rounds


def weights(d): return (1 / d.groupby("series").ticker.transform("size") ** .5).to_numpy() * 100      # so one busy series can't drown out the rest


# ---------- trading and scoring
def bets(d, E, sure, worse=0.0):
    """What it would have bought, in time order. It decides on what it saw; the price paid is the one on offer a minute later."""
    side = E.argmax(1); d = d.assign(side=side, e=E.max(1)); d = d[d.e >= max(sure, 1e-9)].sort_values(["t", "e"], ascending=[True, False], kind="stable").drop_duplicates("ticker")
    d = d[d.groupby("event").cumcount() < 3]; p = np.where(d.side == 0, d.ask_next, 1 - d.bid_next); won = np.where(d.side == 0, d.yes, 1 - d.yes); pnl, cost = money(p, won, worse); ok = p + worse <= .99; return d.assign(price=p + worse, won=won, pnl=pnl, cost=cost)[ok]


def t_day(b):
    if len(b) < 6: return 0.0
    m = b.pnl.mean(); s = (b.pnl - m).groupby(b.day).sum(); return float(m * len(b) / (math.sqrt((s ** 2).sum()) + 1e-9))


def line(name, b):
    if not len(b): return f"| {name} | 0 | | | | |"
    p = b.pnl.sum(); return f"| {name} | {len(b):,} | {int(b.won.sum()):,} | {100 * b.price.mean():.0f}c | {'-' if p < 0 else '+'}${abs(p):,.2f} ({100 * p / b.cost.sum():+.1f}%) | {t_day(b):+.1f} |"


def run(d):
    d = prepare(d); groups = sorted(d.group.unique()); first = d.groupby("event").day.transform("min")
    tr, va, te = d[d.day < STUDY], d[(d.day >= STUDY) & (d.day < EXAM) & (first >= STUDY)], d[(d.day >= EXAM) & (first >= EXAM)]; pre = d[d.day < EXAM]      # an event never sits on both sides
    H_ = ["| | Bets | Won | Average price | Profit | t by day |", "|---|---|---|---|---|---|"]; tries, made = [], {}
    for name, f in (("networks", networks), ("trees", trees)):
        g, n = f(tr, va, groups); E = g(va); made[name] = (f, n)
        for s in SURE: b = bets(va, E, s, .01); tries.append((b.pnl.sum() if len(b) >= 200 else -1e9, name, s, b))
        print(name, "done, settings", n, flush=True)
    best = max(tries, key=lambda x: x[0]); _, name, sure, _ = best; f, n = made[name]
    if best[0] <= 0: name, sure = max((x for x in tries if x[0] > -1e9), key=lambda x: x[0], default=(0, "trees", 1.0, None))[1:3]; f, n = made[name]
    g, _ = f(pre, None, groups, n); E = g(te); b1, b0 = bets(te, E, sure, .01), bets(te, E, sure); ok = len(b1) >= 500 and b1.pnl.sum() > 0 and t_day(b1) >= 2.5
    L = ["# The money learner, version 1", "", f"Run {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC. {d.ticker.nunique():,} markets from {d.series.nunique()} series, {len(d):,} moments. Fake money, $10 a bet, after fees.", "", f"**Verdict: {'PASS (earns a live paper bot)' if ok else 'NOT PASSED'}.**", "",
         f"## The test: December 1-28, never seen ({te.ticker.nunique():,} markets)", "", f"Winner of the November exam: {name}, betting when it expects ${sure:.2f}+ on a $10 bet." + ("" if best[0] > 0 else " (Nothing made money in November; this lost the least.)"), ""] + H_ + [line("**1c worse (the test)**", b1), line("at the offer", b0), ""]
    L += ["By kind of market, 1c worse", ""] + H_ + [line(k, x) for k, x in sorted(b1.groupby("group"), key=lambda z: -len(z[1]))] + ["", "By price paid, 1c worse", ""] + H_ + [line(str(k), x) for k, x in b1.groupby(pd.cut(b1.price, [0, .2, .4, .6, .8, 1]), observed=True)]
    L += ["", "## The November exam, 1c worse", "", "| Learner | How sure | Bets | Profit | t |", "|---|---|---|---|---|"] + [f"| {a} | ${s:.2f} | {len(b):,} | {b.pnl.sum():+,.2f} | {t_day(b):+.1f} |" for _, a, s, b in tries] + ["", f"Studied {len(tr):,} moments, exam {len(va):,}, test {len(te):,}.", ""]
    return "\n".join(L), ok


if __name__ == "__main__":
    if os.path.exists(OUT): print("Already scored. This test runs once."); sys.exit()
    d = pd.concat([pd.read_csv(f) for f in sorted(glob.glob("trader_*.csv.gz"))], ignore_index=True).drop_duplicates(["ticker", "t"]); print(len(d), "moments;", d.groupby("group").ticker.nunique().to_dict(), d.day.str[:7].value_counts().sort_index().to_dict(), flush=True)
    if len(d) < 30000 or (d.day >= EXAM).sum() < 4000 or (d.day < STUDY).sum() < 10000: raise SystemExit("Not scored: too little data arrived")
    text, _ = run(d); open(OUT, "w").write(text); print(text)
