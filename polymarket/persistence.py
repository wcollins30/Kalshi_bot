"""Do Polymarket's best traders stay the best? Rank wallets by profit in one window, score them in the next."""
import numpy as np, pandas as pd
df = pd.read_csv("polymarket/out/pnl_daily.csv.gz")
df["d"] = pd.to_datetime(df.timestamp, unit="s").dt.normalize()
df = df.sort_values(["wallet", "timestamp"])
# cumulative check
mono = df.groupby("wallet").volume_usdc.apply(lambda s: (s.diff().dropna() >= -1e-6).mean()).median()
print(f"volume_usdc looks cumulative in {mono:.0%} of steps (median wallet)")
W = df.groupby("wallet")

def at(date):  # last cumulative value on or before date
    x = df[df.d <= pd.Timestamp(date)].groupby("wallet").last()
    return x[["economic_pnl", "realized_pnl", "volume_usdc"]]

def window(a, b):
    s, e = at(a), at(b)
    j = e.join(s, rsuffix="_0", how="left").fillna(0)
    return pd.DataFrame({"pnl": j.economic_pnl - j.economic_pnl_0, "vol": j.volume_usdc - j.volume_usdc_0})

def test(A, B, min_vol=50_000):
    a, b = window(*A), window(*B)
    j = a.join(b, lsuffix="_A", rsuffix="_B", how="inner")
    j = j[(j.vol_A >= min_vol) & (j.vol_B >= min_vol)]
    j["roi_A"], j["roi_B"] = j.pnl_A / j.vol_A, j.pnl_B / j.vol_B
    print(f"\n=== Rank on {A[0]}..{A[1]}, score on {B[0]}..{B[1]} ({len(j)} wallets active >= ${min_vol:,} in both)")
    for key in ("pnl", "roi"):
        q = pd.qcut(j[f"{key}_A"].rank(method="first"), 5, labels=["bottom 20%", "2nd", "3rd", "4th", "top 20%"])
        g = j.groupby(q, observed=True).agg(n=("pnl_B", "size"), A_median=(f"{key}_A", "median"), B_median_pnl=("pnl_B", "median"),
                                             B_profitable=("pnl_B", lambda s: (s > 0).mean()), B_median_roi=("roi_B", "median"))
        print(f"-- grouped by {'dollar profit' if key=='pnl' else 'profit per $ traded'} in the first window")
        print(g.to_string(float_format=lambda x: f"{x:,.3f}"))
        print(f"   rank correlation first vs second window ({key}): {j[f'{key}_A'].corr(j[f'{key}_B'], method='spearman'):+.2f}")
    top = j.sort_values("pnl_A", ascending=False).head(20)
    rb = j.pnl_B.rank(ascending=False)
    print(f"-- top 20 by profit in first window: {(top.pnl_B > 0).sum()} profitable in second; {(rb[top.index] <= 100).sum()} still in top 100 of {len(j)}; median second-window profit ${top.pnl_B.median():,.0f}; median margin {top.roi_B.median():+.2%}")
    return j

j1 = test(("2026-06-01", "2026-08-31"), ("2026-08-31", "2026-11-30"))
j0 = test(("2026-03-01", "2026-05-31"), ("2026-05-31", "2026-08-31"))
j1.to_csv("polymarket/out/persistence_jun_nov.csv")
# margin distribution: what a copier would need
print("\nMedian profit per $ traded, all active wallets Sep-Nov:", f"{j1.roi_B.median():+.2%}; top quintile by Jun-Aug margin -> Sep-Nov margin {j1[j1.roi_A.rank(pct=True) > .8].roi_B.median():+.2%}")

# --- copyability: slow traders (few trades) vs fast ones, using Jun-Aug -> Sep-Nov
def trades_in(a, b):
    s = df[df.d <= pd.Timestamp(a)].groupby("wallet").trade_count.last(); e = df[df.d <= pd.Timestamp(b)].groupby("wallet").trade_count.last()
    return (e - s.reindex(e.index).fillna(0))
tA = trades_in("2026-06-01", "2026-08-31")
j1["trades_A"] = tA.reindex(j1.index); j1["usd_per_trade"] = j1.vol_A / j1.trades_A.clip(lower=1); j1["trades_per_day"] = j1.trades_A / 91
print("\n=== Copyability (Jun-Aug traits -> Sep-Nov results)")
j1["speed"] = pd.qcut(j1.trades_per_day.rank(method="first"), 3, labels=["slow", "medium", "fast"])
for sp, g in j1.groupby("speed", observed=True):
    top = g[g.roi_A.rank(pct=True) > .8]
    print(f"{sp:>6}: {len(g)} wallets, trades/day median {g.trades_per_day.median():,.0f}, $/trade median ${g.usd_per_trade.median():,.0f} | "
          f"top-margin fifth ({len(top)}): Jun-Aug margin {top.roi_A.median():+.1%} -> Sep-Nov margin {top.roi_B.median():+.2%}, profitable {(top.pnl_B>0).mean():.0%}")
