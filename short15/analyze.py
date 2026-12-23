"""Score a FIXED list of simple rules on Kalshi's 15-minute markets. Paper only.

Rules and pass marks were written down on Dec 23, 2026, BEFORE any of this data was seen. Don't tune them to the results.
Rules (one bet per market per rule, buy at the ask, taker fee, hold to the end), each at 12, 8, 5 and 3 minutes left:
  favorite_5c  buy the 70-98c side if the bid-ask gap is 5c or less (same rule as the live favorite trader)
  favorite_1c  same, but gap 1c or less
  follow       the YES mid moved 10c+ in the last 2 minutes: buy the side it moved toward (gap <= 5c, price 5-95c)
  fade         same trigger, buy the other side
Early = first 60% of the calendar dates in each series, later = the rest.
  PASS    100+ bets in both parts and profitable after fees in both.
  STRONG  PASS, plus t >= 2 early and t >= 2 later (t = average return / its standard error, by day, so a bad day counts once).
Hundreds of combinations are scored, so a few plain PASSes are expected by luck. Only STRONG is a lead, and even that needs live paper testing."""
import argparse, glob, math, os
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
MINS, STAKE, MIN_BETS = (12, 8, 5, 3), 10, 100


def load(d):
    q = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(os.path.join(d, "**", "*.csv.gz"), recursive=True))], ignore_index=True)
    q = q.drop_duplicates(["ticker", "mins_left"]); q["day"] = pd.to_datetime(q.close, utc=True).dt.date
    return q


def bets(q):
    q = q.assign(gap=(q.yes_ask - q.yes_bid).round(4), mid=(q.yes_ask + q.yes_bid) / 2)
    old = q[["ticker", "mins_left", "mid"]].assign(mins_left=lambda x: x.mins_left - 2).rename(columns={"mid": "mid2"})
    q = q[q.mins_left.isin(MINS)].merge(old, on=["ticker", "mins_left"], how="left")
    q = q[(q.gap >= 0) & (q.yes_bid > 0) & (q.yes_ask < 1)]
    out = []
    for yes in (True, False):
        s = q.assign(yes=yes, price=(q.yes_ask if yes else 1 - q.yes_bid).round(4), won=q.result == ("yes" if yes else "no"))
        mv = (s.mid - s.mid2).round(4) * (1 if yes else -1)
        fav, mom = s.price.between(.70, .98), s.price.between(.05, .95) & (s.gap <= .05)
        for name, k in (("favorite_5c", fav & (s.gap <= .05)), ("favorite_1c", fav & (s.gap <= .01)),
                        ("follow", mom & (mv >= .10)), ("fade", mom & (mv <= -.10))):
            out.append(s[k].assign(rule=name))
    b = pd.concat(out, ignore_index=True)
    n = (STAKE / b.price).astype(int).clip(lower=1)
    b["fee"] = np.ceil((.07 * n * b.price * (1 - b.price) * 100).round(6)) / 100
    b["cost"] = n * b.price + b.fee; b["pnl"] = n * b.won - b.cost
    return b


def score(x):
    """bets, return, t-value using daily totals"""
    if not len(x): return 0, float("nan"), float("nan")
    d = x.groupby("day")[["pnl", "cost"]].sum(); r = d.pnl.sum() / d.cost.sum(); m = len(d)
    if m < 5: return len(x), r, float("nan")
    se = math.sqrt(((d.pnl - r * d.cost) ** 2).sum() * m / (m - 1)) / d.cost.sum()
    return len(x), r, r / se if se else float("nan")


def table(b, key):
    rows = []
    for (k, rule, m), x in b.groupby([key, "rule", "mins_left"]):
        (n1, r1, t1), (n2, r2, t2) = score(x[x.early]), score(x[~x.early])
        ok = n1 >= MIN_BETS and n2 >= MIN_BETS
        v = "too few" if not ok else "STRONG" if min(r1, r2) > 0 and t1 >= 2 and t2 >= 2 else "PASS" if min(r1, r2) > 0 else ""
        rows.append((k, rule, m, n1, r1, t1, n2, r2, t2, x.pnl.sum(), v))
    return pd.DataFrame(rows, columns=[key, "rule", "mins_left", "n_early", "ret_early", "t_early", "n_later", "ret_later", "t_later", "pnl", "verdict"])


def md(t, key):
    L = [f"| {key} | Rule | Min left | Early bets | Return | t | Later bets | Return | t | P&L | Verdict |", "|" + "---|" * 11]
    for r in t.itertuples(index=False):
        L.append(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]:+.1%} | {r[5]:+.1f} | {r[6]} | {r[7]:+.1%} | {r[8]:+.1f} | ${r[9]:+,.0f} | {r[10]} |")
    return L


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("quotes"); ap.add_argument("--out", default=os.path.join(HERE, "out")); a = ap.parse_args()
    q = load(a.quotes); groups = dict(l.split() for l in open(os.path.join(HERE, "series.txt")) if l.strip() and l[0] != "#")
    q["group"] = q.series.map(groups).fillna("control")
    span = q.groupby("series").day.agg(["min", "max"]); cut = {s: r["min"] + (r["max"] - r["min"]) * .6 for s, r in span.iterrows()}
    b = bets(q); b["early"] = b.day <= b.series.map(cut)
    S, G = table(b, "series"), table(b, "group"); T = S[S.verdict != "too few"]
    L = ["# 15-minute markets: fixed rules, early vs later data", "", "Paper only, $10 per bet, buy at the ask, taker fee, hold to the end.", "",
         f"{q.ticker.nunique():,} markets in {q.series.nunique()} series. {len(T)} series/rule/time combinations had enough bets: "
         f"{T.verdict.isin(['PASS', 'STRONG']).sum()} profitable in both halves, {(T.verdict == 'STRONG').sum()} STRONG. "
         f"Median return {T.ret_early.median():+.1%} early, {T.ret_later.median():+.1%} later.", "",
         "Fills are assumed at the quoted price: how many contracts were really there is not in this data.", "", "## By group", *md(G, "group"), "",
         "## Series that passed", *md(T[T.verdict != ""].sort_values("t_later", ascending=False), "series"), "", "## Data", 
         "| Series | Markets | First | Last | Median gap | Median contracts/min |", "|---|---|---|---|---|---|"]
    for s, x in q.groupby("series"):
        L.append(f"| {s} | {x.ticker.nunique()} | {x.day.min()} | {x.day.max()} | {(x.yes_ask - x.yes_bid).median() * 100:.1f}c | {x.volume.median():.0f} |")
    os.makedirs(a.out, exist_ok=True)
    pd.concat([S, G.rename(columns={"group": "series"})]).round(4).to_csv(os.path.join(a.out, "results.csv"), index=False)
    open(os.path.join(a.out, "report.md"), "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__": main()
