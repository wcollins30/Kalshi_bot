"""Rain model backtest: use forecasts to CHOOSE rain bets (either side, any price), graded honestly.

1. Every settled KXRAIN market with its bid/ask 24/18/12/6h before close (scanner/out/rain_quotes_*.csv).
2. Day-before forecasts from 5 weather models (scanner/rain_features.py), per station and local day.
3. Logistic model -> chance of rain. Walk-forward: each month is predicted by a model trained ONLY on earlier months.
4. Bet when the model's chance beats the price by the edge threshold after fees; one $10 bet per market,
   at the first of 24/18/12/6h where it qualifies (bid-ask gap <= 5c, price 5-97c, enough to fill not checked).
5. Same test months, same quotes: the current simple rule ("no rain" at 70-98c, forecast chance < 50%).
Also saves the model trained on everything to scanner/out/rain_model.json for the live paper trader.
Writes scanner/out/rain_model_report.md, rain_model_bets.csv, rain_features.csv."""
import glob, json, os, sys
import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression

H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, ".."); OUT = os.path.join(ROOT, "scanner", "out")
sys.path.insert(0, os.path.join(ROOT, "scanner")); sys.path.insert(0, H)
from rain_forecast import STATIONS
from rain_features import daily_features
import weather_backtest as wb

HOURS = (24, 18, 12, 6)
LIVE_EDGE = 0.05          # pre-registered threshold for the live paper trader (edge per $ of price, after fees)
EDGES = (0.03, 0.05, 0.08, 0.12, 0.20)
MIN_TRAIN_DAYS = 45


def load():
    q = pd.concat([pd.read_csv(f) for f in glob.glob(os.path.join(OUT, "rain_quotes_*.csv")) if os.path.getsize(f) > 10])
    q = q.drop_duplicates("ticker"); q = q[q.city.isin(STATIONS)].copy()
    fpath = os.path.join(OUT, "rain_features.csv")
    feats = []
    for code in sorted(q.city.unique()):
        _, lat, lon = STATIONS[code]
        f = daily_features(lat, lon, q.day.min(), q.day.max())
        if len(f): feats.append(f.assign(city=code).rename_axis("day").reset_index())
        print("features", code, len(f), flush=True)
    F = pd.concat(feats); F.to_csv(fpath, index=False)
    d = q.merge(F, on=["city", "day"], how="left")
    d["y"] = (d.result == "yes").astype(int)
    return d


def fit(X, y):
    mu, sd = X.mean(), X.std().replace(0, 1)
    Z = ((X - mu) / sd).fillna(0)
    m = LogisticRegression(C=0.5, max_iter=2000).fit(Z, y)
    return m, mu, sd


def bet_rows(d, p_col, edge):
    """One bet per market at the first hour where the model's edge (per $ of price, after fee) clears `edge`."""
    out = []
    for r in d.itertuples():
        p = getattr(r, p_col)
        if pd.isna(p): continue
        for hrs in HOURS:
            bid, ask = getattr(r, f"bid{hrs}"), getattr(r, f"ask{hrs}")
            if pd.isna(bid) or pd.isna(ask) or ask - bid > 0.05: continue
            best = None
            for side, price, pw in (("YES", ask, p), ("NO", round(1 - bid, 4), 1 - p)):
                if not 0.05 <= price <= 0.97: continue
                k = max(int(10 // price), 1); fee = wb.taker_fee(k, price, 0.07)
                e = (pw - price - fee / k) / price
                if e >= edge and (best is None or e > best[0]): best = (e, side, price, k, fee, pw)
            if best:
                e, side, price, k, fee, pw = best
                won = (r.y == 1) == (side == "YES")
                out.append(dict(ticker=r.ticker, city=r.city, day=r.day, month=r.day[:7], hrs=hrs, side=side, price=price,
                                model_p=round(pw, 3), edge=round(e, 3), won=int(won), cost=round(k * price + fee, 2),
                                pnl=round(k * ((1 - price) if won else -price) - fee, 2)))
                break
    return pd.DataFrame(out)


def simple_rule(d):
    out = []
    pop = d.get("best_match_pop_max")
    for i, r in enumerate(d.itertuples()):
        fp = pop.iloc[i] if pop is not None else np.nan
        if pd.isna(fp) or fp >= 0.5: continue
        for hrs in HOURS:
            bid, ask = getattr(r, f"bid{hrs}"), getattr(r, f"ask{hrs}")
            if pd.isna(bid) or pd.isna(ask) or ask - bid > 0.05: continue
            price = round(1 - bid, 4)
            if not 0.70 <= price <= 0.98: continue
            k = max(int(10 // price), 1); fee = wb.taker_fee(k, price, 0.07); won = r.y == 0
            out.append(dict(ticker=r.ticker, city=r.city, day=r.day, month=r.day[:7], hrs=hrs, side="NO", price=price, won=int(won),
                            cost=round(k * price + fee, 2), pnl=round(k * ((1 - price) if won else -price) - fee, 2)))
            break
    return pd.DataFrame(out)


def summ(b):
    if not len(b): return "0 bets"
    return f"{len(b)} bets, won {b.won.mean() * 100:.1f}%, P&L ${b.pnl.sum():,.2f}, return {b.pnl.sum() / b.cost.sum() * 100:+.1f}%"


def luck(b, n=4000):
    if len(b) < 5: return float("nan")
    rng = np.random.default_rng(3); p = b.pnl.to_numpy(); days = b.day.to_numpy()
    u = np.unique(days); by = {x: p[days == x].sum() for x in u}; v = np.array([by[x] for x in u])
    return float((v[rng.integers(0, len(v), (n, len(v)))].sum(1) < 0).mean() * 100)


def main():
    d = load()
    feats = [c for c in d.columns if c.endswith(("_mm", "_wet", "_pop_max", "_pop_mean"))]
    feats = [c for c in feats if d[c].notna().mean() > 0.5]
    print(len(d), "markets;", d.day.min(), "to", d.day.max(), "; features:", feats, flush=True)
    d["month"] = d.day.str[:7]; months = sorted(d.month.unique()); d["p"] = np.nan
    first_day = pd.to_datetime(d.day.min())
    for mth in months:
        tr = d[d.month < mth]
        if len(tr) < 200 or (pd.to_datetime(mth + "-01") - first_day).days < MIN_TRAIN_DAYS: continue
        m, mu, sd = fit(tr[feats], tr.y)
        te = d.month == mth
        d.loc[te, "p"] = m.predict_proba(((d.loc[te, feats] - mu) / sd).fillna(0))[:, 1]
    test = d[d.p.notna()].copy()
    L = ["# Rain model backtest (forecasts choose the bets)", "",
         f"{len(d)} settled rain markets, {d.day.min()} to {d.day.max()}, {d.city.nunique()} cities. "
         f"Test set (each month predicted by a model trained only on earlier months): {len(test)} markets, "
         f"{test.day.min() if len(test) else '-'} to {test.day.max() if len(test) else '-'}.",
         f"Forecast inputs: {', '.join(feats)}.", ""]
    # accuracy vs the market (lower Brier = better)
    L += ["## Who predicts rain better: the model or the market price?", "", "Brier score (lower is better) on the test set.", "",
          "| When | Markets | Model | Market mid | Model + market average |", "|---|---|---|---|---|"]
    for hrs in HOURS:
        t = test[test[f"bid{hrs}"].notna() & test[f"ask{hrs}"].notna()]
        if not len(t): continue
        mid = (t[f"bid{hrs}"] + t[f"ask{hrs}"]) / 2
        b = lambda p: ((p - t.y) ** 2).mean()
        L.append(f"| {hrs}h before close | {len(t)} | {b(t.p):.4f} | {b(mid):.4f} | {b((t.p + mid) / 2):.4f} |")
    L += ["", "## Calibration (test set, 24h before close)", "", "| Model chance | Markets | Actually rained | Market mid |", "|---|---|---|---|"]
    t = test[test.bid24.notna()].copy(); t["bin"] = pd.cut(t.p, [0, .05, .15, .3, .5, .7, .85, .95, 1])
    for k, x in t.groupby("bin", observed=True):
        L.append(f"| {k} | {len(x)} | {x.y.mean() * 100:.0f}% | {((x.bid24 + x.ask24) / 2).mean() * 100:.0f}c |")
    # trading
    L += ["", "## Trading the model vs the simple rule (test months only, $10 per bet)", "",
          "| Strategy | Result | Chance it's a loser |", "|---|---|---|"]
    allb = {}
    for e in EDGES:
        b = bet_rows(test, "p", e); allb[e] = b
        L.append(f"| Model, edge {int(e * 100)}%+{' (live setting)' if e == LIVE_EDGE else ''} | {summ(b)} | {luck(b):.0f}% |")
    s = simple_rule(test)
    L.append(f"| Simple rule: 'no rain' 70-98c + forecast agrees | {summ(s)} | {luck(s):.0f}% |")
    b = allb[LIVE_EDGE]
    if len(b):
        L += ["", f"## Model at the live setting ({int(LIVE_EDGE * 100)}% edge): breakdowns", "", "| Group | Result |", "|---|---|"]
        for side, x in b.groupby("side"): L.append(f"| {'Rain' if side == 'YES' else 'No rain'} bets | {summ(x)} |")
        b["band"] = pd.cut(b.price, [0, .3, .5, .7, .85, .97])
        for k, x in b.groupby("band", observed=True): L.append(f"| Price {k} | {summ(x)} |")
        for k, x in b.groupby("hrs"): L.append(f"| Placed {k}h before close | {summ(x)} |")
        for k, x in b.groupby("month"): L.append(f"| {k} | {summ(x)} | ")
        L.append(f"| Bets per day | {len(b) / b.day.nunique():.1f} on {b.day.nunique()} days |")
        L += ["", "| Month | Model | Simple rule |", "|---|---|---|"]
        for mth in sorted(set(b.month) | set(s.month if len(s) else [])):
            L.append(f"| {mth} | {summ(b[b.month == mth])} | {summ(s[s.month == mth]) if len(s) else '-'} |")
        b.to_csv(os.path.join(OUT, "rain_model_bets.csv"), index=False)
    # final model for live use
    m, mu, sd = fit(d[feats], d.y)
    json.dump(dict(features=feats, coef=[float(c) for c in m.coef_[0]], intercept=float(m.intercept_[0]),
                   mean=[float(mu[f]) for f in feats], std=[float(sd[f]) for f in feats], edge=LIVE_EDGE, min_features=max(3, len(feats) // 2),
                   trained_through=str(d.day.max()), n=int(len(d))), open(os.path.join(OUT, "rain_model.json"), "w"), indent=1)
    L += ["", "Read with care: test months are out-of-sample, but the data covers about one season. "
          "Fills are assumed at the quoted price; the live paper trader checks how many contracts actually sit there."]
    open(os.path.join(OUT, "rain_model_report.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
