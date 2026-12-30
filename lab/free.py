"""Can a learner with no formula in it do better? One experiment on past data. No bets, no keys, no effect on the bots.

Everything below was fixed before the first run on real prices (Dec 29, 2026):
  Data     same as lab/clues.py: 180 days of Coinbase one-minute prices and volume for BTC, ETH, SOL; Kalshi quotes saved in the repo.
  Learners today         today's learner (the formula, plus a few weights)
           free          boosted trees that never see the formula: only time left, lead, each of the last 15 one-minute moves, longer
                         moves, choppiness, volume, clock, and the other two coins. They find their own combinations.
           free+formula  the same trees, starting from today's learner's odds and free to move anywhere from there
           free+kalshi   the same trees, starting from Kalshi's price and looking for when it is wrong (saved-quote windows only)
  Mirror   every past window is also shown upside down (all moves flipped, YES and NO swapped), so a rising or falling few months
           can't teach a false lean. This and the tree settings were chosen on made-up prices only, never on real ones.
  Test     five steps forward in time: train on everything before, test on the next 12% of days, never the reverse.
           How long the trees train is chosen on the last 15% of the training days, never on the test days.
  Grade    average miss (Brier) on the same moments; t counted by day.
  Passes   only by beating KALSHI'S PRICE with t >= 2.5. Beating today's learner (t >= 2.5) is worth knowing but earns no bets.
           Settings are not tuned after seeing results.
  Money    first moment per window with 5+ points of edge after fees, $10, at the saved ask (for information).
Results: lab/out/free.md"""
import datetime as dt, json, os, sys, time
import numpy as np, lightgbm as lgb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clues as C

SEEDS, MAX_ROUNDS = (1, 2, 3), 1500
P = dict(objective="binary", metric="binary_logloss", learning_rate=0.03, num_leaves=15, min_data_in_leaf=2000, feature_fraction=0.6,
         bagging_fraction=0.7, bagging_freq=1, lambda_l2=20, verbosity=-1, num_threads=os.cpu_count(), deterministic=True, force_row_wise=True)
SPANS = (30, 60, 240, 1440)


def raw(first, coin, data, T):
    """Plain facts known at each moment. Nothing here comes from the formula. Returns (names, columns)."""
    i = ((T[:, C.OPEN] - first) // 60).astype(int); j = i + 14 - T[:, C.MARK].astype(int); cols = {"time left": T[:, C.MARK], "lead": T[:, C.LEAD]}
    b = np.log(data[coin][1]); r = np.diff(b, prepend=b[0])
    for k in range(15): cols[f"move {k + 1} min ago"] = r[j - k]
    for k in SPANS: cols[f"move over {k} min"] = b[j] - b[j - k]
    for n, k in enumerate((5, 15, 60, 240, 1440)): cols[f"choppiness {k} min"] = T[:, C.VOLA.start + n]
    cols["volume 5 min"], cols["volume 60 min"] = T[:, 18], T[:, 19]
    when = T[:, C.OPEN] + 900 - 60 * T[:, C.MARK]; cols["hour"] = when % 86400 / 3600; cols["day of week"] = (when // 86400 + 3) % 7
    for other in C.COINS:
        if other == coin: continue
        x = np.log(data[other][1]); cum = np.cumsum(np.diff(x, prepend=x[0]) ** 2)
        cols[f"{other} since open"] = x[j] - x[i - 1]
        for k in (1, 5, 15, 60): cols[f"{other} move {k} min"] = x[j] - x[j - k]
        cols[f"{other} choppiness 60 min"] = np.log(np.maximum((cum[j] - cum[j - 60]) / 60, 1e-10))
    return list(cols), np.column_stack(list(cols.values()))


def mirror(X, names):
    """The same moments upside down: every signed move flipped."""
    s = np.array([-1.0 if n == "lead" or "move" in n or "since open" in n or n == "formula's odds" else 1.0 for n in names]); return X * s


def grow(X, T, y, now, names, start=None):
    """Trees trained on (X, y). start: log-odds to begin from. Returns (predict, share of the work done by each clue, rounds)."""
    w = 0.5 ** ((now - T[:, C.OPEN]) / 86400 / C.HALF_LIFE); day = T[:, C.OPEN] // 86400; u = np.unique(day); hold = day >= u[int(len(u) * 0.85)]
    early = ~hold; F = mirror(X, names)
    both = lambda m: dict(data=np.vstack([X[m], F[m]]), label=np.r_[y[m], 1 - y[m]], weight=np.r_[w[m], w[m]], init_score=None if start is None else np.r_[start[m], -start[m]])
    a = lgb.Dataset(**both(early)); v = lgb.Dataset(**both(hold), reference=a)
    m = lgb.train({**P, "seed": 1}, a, MAX_ROUNDS, valid_sets=[v], callbacks=[lgb.early_stopping(75, verbose=False)]); best = m.best_iteration
    if start is not None:                                     # "change nothing" is allowed to win
        p0, p1 = C.sig(start[hold]), C.sig(start[hold] + m.predict(X[hold], raw_score=True)); ll = lambda p: -np.average(np.where(y[hold] > 0, np.log(p), np.log(1 - p)), weights=w[hold])
        if ll(p1) >= ll(p0): return (lambda Z, z: C.sig(z)), np.zeros(X.shape[1]), 0
    ms = [lgb.train({**P, "seed": k}, lgb.Dataset(**both(np.ones(len(X), bool))), best) for k in SEEDS]
    gain = sum(k.feature_importance("gain") for k in ms)
    def predict(Z, z=None):
        q = np.mean([k.predict(Z, raw_score=True) for k in ms], 0); return C.sig(q + (0 if z is None else z))
    return predict, gain / max(gain.sum(), 1e-9), best


def verdict(t): return "YES" if t >= 2.5 else "worse" if t <= -2.5 else "no"


def main(first, data, out):
    L = ["# Does a learner with no formula do better?", "", f"Run {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC on {C.DAYS} days of past prices. Paper research only; the running bots were not touched.",
         "Average miss: lower is better. t is counted by day; 2.5 or more counts as real. Only beating Kalshi's price is a pass.", ""]; res = {}
    for coin in C.COINS:
        T = C.table(first, coin, data); T = T[np.argsort(T[:, C.OPEN], kind="stable")]; names, X = raw(first, coin, data, T); d = T[:, C.OPEN] // 86400
        days = np.unique(d); edges = days[(len(days) * np.array([.4, .52, .64, .76, .88])).astype(int)].tolist() + [days[-1] + 1]
        Q = C.quotes(coin); keys = [(int(o), int(m)) for o, m in T[:, :2]]; has = np.array([k in Q for k in keys]); q = np.array([Q.get(k, (np.nan, np.nan, 0)) for k in keys], float)
        mid = (q[:, 0] + q[:, 1]) / 2; ky = np.where(has, q[:, 2], T[:, C.Y]); N = len(T); pr = {k: np.full(N, np.nan) for k in ("today", "free", "free+formula", "free+kalshi")}; work = {}; rounds = {}
        for a, z in zip(edges, edges[1:]):
            tr, te = d < a, (d >= a) & (d < z); now = a * 86400; tick = time.time()
            wv, wo = C.fit(T[tr], now); f = C.sig(C.odds_inputs(T, wv, False, False) @ wo); pr["today"][te] = f[te]
            # the formula clue for training rows comes from a learner that did not train on them (first half of the days, then second half)
            half = np.median(np.unique(d[tr])); clue = f.copy()
            for x, y_ in ((tr & (d < half), tr & (d >= half)), (tr & (d >= half), tr & (d < half))):
                v2, o2 = C.fit(T[y_], now); clue[x] = C.sig(C.odds_inputs(T[x], v2, False, False) @ o2)
            XF = np.column_stack([X, C.logit(clue)])
            for k, M, s0 in (("free", X, None), ("free+formula", XF, C.logit(clue))):
                g, work[k], n = grow(M[tr], T[tr], T[tr, C.Y], now, names + ["formula's odds"] * (s0 is not None), None if s0 is None else s0[tr])
                pr[k][te] = g(M[te], None if s0 is None else s0[te]); rounds.setdefault(k, []).append(n)
            s1, s2 = tr & has, te & has
            if s1.sum() > 2000 and s2.sum() > 200:
                g, work["free+kalshi"], n = grow(XF[s1], T[s1], ky[s1], now, names + ["formula's odds"], C.logit(mid[s1])); pr["free+kalshi"][s2] = g(XF[s2], C.logit(mid[s2])); rounds.setdefault("free+kalshi", []).append(n)
            print(f"{coin} step done in {time.time() - tick:.0f}s", flush=True)
        te = ~np.isnan(pr["free"]); y = T[te, C.Y]; e = {k: (pr[k][te] - y) ** 2 for k in ("today", "free", "free+formula")}; res[coin] = {}
        L += [f"## {coin}: {len(np.unique(T[te, C.OPEN])):,} unseen windows", "", "| Learner | Average miss | Better than today's by | t | Really better? |", "|---|---|---|---|---|", f"| today | {e['today'].mean():.5f} | | | |"]
        for k in ("free", "free+formula"):
            m, t = C.day_t(d[te], e["today"] - e[k]); L.append(f"| {k} | {e[k].mean():.5f} | {m / e['today'].mean() * 100:+.2f}% | {t:+.1f} | {verdict(t)} |"); res[coin][k] = [float(e[k].mean()), float(t)]
        ok = te & has & ~np.isnan(pr["free+kalshi"])
        if ok.any():
            R = dict(open=T[ok, C.OPEN], mark=T[ok, C.MARK], y=ky[ok], bid=q[ok, 0], ask=q[ok, 1]); ek = (mid[ok] - R["y"]) ** 2
            L += ["", f"Against Kalshi's saved prices ({len(np.unique(R['open'])):,} unseen windows):", "", "| Odds from | Average miss | Better than Kalshi by | t | PASS? | Paper bets | Profit |", "|---|---|---|---|---|---|---|", f"| Kalshi's price | {ek.mean():.5f} | | | | | |"]
            for k in pr:
                p = pr[k][ok]; em = (p - R["y"]) ** 2; m, t = C.day_t(d[ok], ek - em); b = C.money(R, p); pt = C.day_t(b[:, 0], b[:, 1])[1] if len(b) > 5 else 0; pnl, cost = b[:, 1].sum(), max(b[:, 2].sum(), 1)
                L.append(f"| {k} | {em.mean():.5f} | {m / ek.mean() * 100:+.2f}% | {t:+.1f} | {verdict(t)} | {len(b)} | {'-' if pnl < 0 else ''}${abs(pnl):,.0f} ({100 * pnl / cost:+.1f}%, t {pt:+.1f}) |"); res[coin]["vs_kalshi " + k] = [float(em.mean()), float(ek.mean()), float(t), len(b), float(pnl)]
        L += ["", "What each one leaned on most (share of the work, last step):", ""]
        for k, g in work.items():
            nm = names + ["formula's odds"]; top = np.argsort(-g)[:8]; L.append(f"- {k}: " + (", ".join(f"{nm[n]} {100 * g[n]:.0f}%" for n in top if g[n] > 0) or "changed nothing") + f" (rounds of trees per step: {', '.join(map(str, rounds[k]))})")
        L.append("")
    L += ["Limits: saved quotes are one per minute and assume a $10 bet fills at the ask. Strikes are estimated from Coinbase, except that Kalshi's real results are used wherever quotes exist."]
    os.makedirs(out, exist_ok=True); open(os.path.join(out, "free.md"), "w").write("\n".join(L) + "\n"); json.dump(res, open(os.path.join(out, "free.json"), "w"), indent=1); print("\n".join(L)); return res


if __name__ == "__main__":
    end = int(time.time() // 3600) * 3600; begin = end - C.DAYS * 86400
    main(begin, {c: C.filled(*C.candles(c, begin, end)) for c in C.COINS}, os.path.join(C.HERE, "out"))
