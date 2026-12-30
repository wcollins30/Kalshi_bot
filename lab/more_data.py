"""Would more data help Catfish? One check on the saved download. Written Dec 30, 2026, before it was run. No bets, no effect on any bot. December is thrown away on load.

Train on a random 12.5%, 25%, 50% and 100% of the study events (Aug 1 - Oct 31), several random draws each. The last two weeks of October decide when to stop training,
so November is only used to score. Same learners and settings as lab/trader.py.
Score: how far the odds are from what happened in November (average miss, log loss, each market counted once), minus Kalshi's own price. Below zero = better than Kalshi.
Read like this, fixed first (for whichever learner is closer to Kalshi at 100%):
  HELPS       100% misses less than 25% by more than two standard errors, counted by day, and 50% lies between them.
  WORTH IT    it helps, AND it beats Kalshi at 100% or would within two more doublings (four times the data) if the 25% to 100% trend simply carried on.
  Anything else: more of the same data is not the answer.
Profit of the 500 favorite bets is shown for information only. This can't pass or fail Catfish; it only says where to spend effort."""
import glob, os, sys, datetime as dt
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); OUT = os.path.join(H, "out", "more_data.md")
src = open(os.path.join(H, "trader.py")).read(); gate = " * (torch.softmax(net(prep(d))[:, :3], 1)[:, 1:] > .2).numpy()"; assert src.count(gate) == 1
T = {"__name__": "trader_raw", "__file__": os.path.join(H, "trader.py")}; exec(compile(src.replace(gate, ""), "trader_raw", "exec"), T)      # same networks, but showing what they think of every bet, not only the ones they like
STOP = "2026-10-18"; SIZES = [(0.125, 8), (0.25, 8), (0.5, 6), (1.0, 4)]


def odds(d, E):
    """The chance of YES that fits the dollars it expects from buying YES and from buying NO."""
    out = []
    for k, p in enumerate((d.ask, 1 - d.bid)): hit, _ = T["money"](p, 1.0); miss, _ = T["money"](p, 0.0); q = (E[:, k] - miss) / (hit - miss); out.append(q if k == 0 else 1 - q)
    return np.clip(np.mean(out, 0), .003, .997)


def miss(d, q): y = d.yes.to_numpy(); return -(y * np.log(q) + (1 - y) * np.log(1 - q))


def by_day(d, x):
    """Average over markets, and its standard error counted by day."""
    m = pd.DataFrame(dict(k=d.ticker.to_numpy(), day=d.groupby("ticker").day.transform("min").to_numpy(), x=x)).groupby("k").agg(day=("day", "first"), x=("x", "mean")); a = m.x.mean(); return a, float(np.sqrt(((m.x - a).groupby(m.day).sum() ** 2).sum()) / len(m))


def run(d):
    d = T["prepare"](d); groups = sorted(d.group.unique()); first = d.groupby("event").day.transform("min"); ex = d[(d.day >= "2026-11-01") & (first >= "2026-11-01")].reset_index(drop=True)
    st = d[d.day < "2026-11-01"]; last = st.groupby("event").day.transform("max"); stop, tr = st[(st.day >= STOP) & (first[st.index] >= STOP)], st[last < STOP]; ev = np.sort(tr.event.unique()); base = miss(ex, np.clip(ex.mid.to_numpy(), .003, .997)); R = {}
    for share, draws in SIZES:
        for k in range(draws):
            r = np.random.default_rng(1000 * k + int(share * 1000)); a = tr[tr.event.isin(set(r.choice(ev, max(int(len(ev) * share), 1), replace=False)))]; b = stop[stop.event.isin(set(r.choice(np.sort(stop.event.unique()), int(stop.event.nunique() * .8), replace=False)))]      # a different stopping sample each time, so the 100% runs differ too
            for name in ("networks", "trees"):
                f, _ = T[name](a, b, groups); E = f(ex); x = T["bets"](ex, E - np.sort(E.max(1))[::-1][min(len(E) - 1, 4000)] + 1e-6, 0.0, .01).nlargest(500, "e")
                R.setdefault((name, share), []).append((miss(ex, odds(ex, E)) - base, x.pnl.sum(), x.cost.sum(), len(a)))
            print(f"{share:.1%} draw {k + 1}:", {n: round(by_day(ex, R[n, share][-1][0])[0], 5) for n in ("networks", "trees")}, flush=True)
    avg = {k: np.mean([x[0] for x in v], 0) for k, v in R.items()}; L = ["# Would more data help Catfish?", "", f"Run {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC. Scored on {ex.ticker.nunique():,} November markets; December not touched. Kalshi's own average miss there: {by_day(ex, base)[0]:.4f}.", ""]; res = {}
    for name in ("networks", "trees"):
        L += [f"## {name.capitalize()}", "", "| Share of the data | Moments | Miss compared with Kalshi | Give or take | Between draws | 500 favorite bets, average profit |", "|---|---|---|---|---|---|"]
        for share, _ in SIZES:
            v = R[name, share]; m, se = by_day(ex, avg[name, share]); L.append(f"| {share:.1%} | {np.mean([x[3] for x in v]):,.0f} | {m:+.5f} | {se:.5f} | {np.std([by_day(ex, x[0])[0] for x in v]):.5f} | {np.mean([x[1] for x in v]):+,.0f} ({100 * sum(x[1] for x in v) / sum(x[2] for x in v):+.1f}%) |"); res[name, share] = m
        g, se = by_day(ex, avg[name, 1.0] - avg[name, .25]); L += ["", f"100% against 25%: {g:+.5f}, {abs(g) / se:.1f} standard errors {'better' if g < 0 else 'worse'}.", ""]; res[name, "gain"] = (g, g / se)
    n = min(("networks", "trees"), key=lambda n: res[n, 1.0]); g, z = res[n, "gain"]; helps = z <= -2 and min(res[n, .25], res[n, 1.0]) <= res[n, .5] <= max(res[n, .25], res[n, 1.0]); worth = helps and (res[n, 1.0] < 0 or res[n, 1.0] + g < 0)      # 25% to 100% was two doublings, so two more add the same again
    L[2:2] = [f"**{'MORE DATA HELPS' if helps else 'MORE DATA DOES NOT CLEARLY HELP'}{', AND IT LOOKS WORTH IT' if worth else ', BUT NOT ENOUGH TO CATCH KALSHI' if helps else ''}.** Judged on the {n}, the closer learner to Kalshi.", ""]
    return "\n".join(L) + "\n", res


if __name__ == "__main__":
    d = pd.concat([pd.read_csv(f) for f in sorted(glob.glob("trader_*.csv.gz"))], ignore_index=True).drop_duplicates(["ticker", "t"]); d = d[d.day < "2026-12-01"]; print(len(d), "moments before December", flush=True)
    text, _ = run(d); open(OUT, "w").write(text); print(text)
