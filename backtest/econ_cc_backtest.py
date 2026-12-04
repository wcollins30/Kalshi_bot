"""Are Kalshi's data-release markets mispriced? Carbon Arc markets (credit card spend, point-of-sale, app downloads,
foot traffic, ad spend) and economics releases (CPI family, jobs, GDP, weekly data).

Collect (sharded): every settled market in these series over the last ~18 months, with bid/ask 168/72/24/6/1 hours
before close (hourly candles), result, strike and settlement value.
Report: per group - calibration (is a 20c contract really 20%?), the favorite rule, buying longshots, spreads,
all after fees, with a cluster-by-event "chance it's a loser".
Usage: python backtest/econ_cc_backtest.py SHARD NSHARDS | report"""
import csv, datetime as dt, glob, os, sys, time
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, "..")
sys.path.insert(0, H); sys.path.insert(0, os.path.join(ROOT, "gas"))
import weather_backtest as wb
from collect import hourly_candles

OUT = os.path.join(ROOT, "scanner", "out")
HOURS = (168, 72, 24, 6, 1)
ECON = {"KXCPI": "CPI family", "KXCPICORE": "CPI family", "KXCPIYOY": "CPI family", "KXCPICOREYOY": "CPI family",
        "KXPCECORE": "CPI family", "KXUSPPI": "CPI family", "KXECONSTATCPI": "CPI family", "KXECONSTATCPIYOY": "CPI family",
        "KXPAYROLLS": "Jobs", "KXU3": "Jobs", "KXUE": "Jobs", "KXJOBLESSCLAIMS": "Jobs", "KXECONSTATU3": "Jobs",
        "KXGDP": "Other econ", "KX30YMORTW": "Other econ", "KXEIACRUDEW": "Other econ", "KXTGAW": "Other econ"}


def group_of(r):
    if r["series"] in ECON: return ECON[r["series"]]
    if "Carbon Arc" not in str(r.get("source")): return None
    t = r["title"].lower()
    if "credit card" in t: return "CA credit card spend"
    if "point of sale" in t or "array" in t: return "CA point of sale"
    if "app" in t or "download" in t: return "CA app downloads"
    if "foot traffic" in t: return "CA foot traffic"
    if "ad spend" in t: return "CA ad spend"
    return "CA other"


def series_list():
    seen = {}
    for r in csv.DictReader(open(os.path.join(OUT, "series_all.csv"))):
        g = group_of(r)
        if g: seen.setdefault(r["series"], dict(r, group=g))
    return sorted(seen.values(), key=lambda r: r["series"])


def num(v):
    try: return float(v)
    except (TypeError, ValueError): return None


def collect(shard, nshards):
    since = int((dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=540)).timestamp())
    mine = [r for i, r in enumerate(series_list()) if i % nshards == shard]
    rows, t0 = [], time.time()
    for r in mine:
        ms = [m for m in wb.list_settled_markets(r["series"], {"min_close_ts": since}) if m.get("result") in ("yes", "no")]
        for m in ms:
            try:
                c = int(dt.datetime.fromisoformat(m["close_time"].replace("Z", "+00:00")).timestamp())
                o = int(dt.datetime.fromisoformat(m["open_time"].replace("Z", "+00:00")).timestamp())
            except Exception: continue
            if c < since: continue
            cs = hourly_candles(r["series"], m["ticker"], max(o, c - 170 * 3600), c) or []; time.sleep(0.03)
            row = dict(series=r["series"], group=r["group"], event=m.get("event_ticker"), ticker=m["ticker"], close=c,
                       result=m["result"], strike_type=m.get("strike_type"), floor=m.get("floor_strike"), cap=m.get("cap_strike"),
                       settle_value=wb.pick(m, "expiration_value"), volume=wb.pick(m, "volume_fp", "volume"))
            for hrs in HOURS:
                ts = c - hrs * 3600
                q = [x for x in cs if x[0] and x[0] <= ts and ts - x[0] <= 6 * 3600 and x[1] is not None and x[2] is not None]
                bid, ask = (q[-1][1], q[-1][2]) if q else ("", "")
                row.update({f"bid{hrs}": bid, f"ask{hrs}": ask})
            rows.append(row)
        print(f"  {r['series']} ({r['group']}): {len(ms)} settled, rows {len(rows)}, {(time.time() - t0) / 60:.0f} min", flush=True)
    with open(os.path.join(OUT, f"econcc_{shard}.csv"), "w", newline="") as fh:
        if rows:
            w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)


def report():
    import numpy as np, pandas as pd
    d = pd.concat([pd.read_csv(f, low_memory=False) for f in glob.glob(os.path.join(OUT, "econcc_*.csv")) if os.path.getsize(f) > 10]).drop_duplicates("ticker").reset_index(drop=True)
    d["y"] = (d.result == "yes").astype(int)

    def bets(x, hrs, lo, hi, max_gap):
        out = []
        b, a = x[f"bid{hrs}"], x[f"ask{hrs}"]
        ok = b.notna() & a.notna() & ((a - b) <= max_gap)
        for side, price, won in (("YES", a, x.y == 1), ("NO", 1 - b, x.y == 0)):
            m = ok & (price >= lo) & (price <= hi)
            if not m.any(): continue
            p = price[m].round(4); k = np.maximum((10 // p).astype(int), 1)
            fee = np.array([wb.taker_fee(int(kk), float(pp), 0.07) for kk, pp in zip(k, p)])
            w = won[m].astype(int)
            out.append(pd.DataFrame(dict(event=x.event[m], price=p, won=w, cost=k * p + fee, pnl=k * np.where(w == 1, 1 - p, -p) - fee)))
        return pd.concat(out) if out else pd.DataFrame(columns=["event", "price", "won", "cost", "pnl"])

    def summ(b):
        if not len(b): return "-"
        ev = b.groupby("event").pnl.sum().to_numpy(); rng = np.random.default_rng(2)
        luck = (ev[rng.integers(0, len(ev), (3000, len(ev)))].sum(1) < 0).mean() * 100
        return f"{len(b)} bets / {len(ev)} events: won {b.won.mean() * 100:.0f}%, {b.pnl.sum() / b.cost.sum() * 100:+.1f}% (loser {luck:.0f}%)"

    L = ["# Data-release markets: are they mispriced? (backtest)", "",
         f"{len(d)} settled markets in {d.event.nunique()} events, {d.series.nunique()} series. $10 bets at the real bid/ask, after fees. "
         "'loser' = chance the result is really a loss (resampling whole events).", ""]
    for g, x in sorted(d.groupby("group"), key=lambda t: -len(t[1])):
        mid24 = (x.bid24 + x.ask24) / 2; spr = (x.ask24 - x.bid24)
        L += [f"## {g}", "", f"{len(x)} markets, {x.event.nunique()} events, {x.series.nunique()} series, "
              f"{pd.to_datetime(x.close, unit='s').min():%Y-%m} to {pd.to_datetime(x.close, unit='s').max():%Y-%m}. "
              f"Median bid-ask gap 24h before close: {spr.median() * 100:.0f}c (only {(spr <= 0.05).mean() * 100:.0f}% of markets at 5c or less).", "",
              "Calibration 24h before close (market mid vs how often YES actually happened):", "",
              "| Mid price | Markets | Avg mid | YES happened |", "|---|---|---|---|"]
        cb = pd.cut(mid24, [0, .05, .15, .3, .5, .7, .85, .95, 1])
        for k, z in x.groupby(cb, observed=True):
            L.append(f"| {k} | {len(z)} | {((z.bid24 + z.ask24) / 2).mean() * 100:.0f}c | {z.y.mean() * 100:.0f}% |")
        L += ["", "| Strategy | 72h before | 24h before | 6h before | 1h before |", "|---|---|---|---|---|"]
        for name, lo, hi, gap in (("Favorite 70-98c, gap <= 5c", .70, .98, .05), ("Favorite 70-98c, gap <= 10c", .70, .98, .10),
                                  ("Favorite 85-97c, gap <= 10c", .85, .97, .10), ("Longshot 3-30c, gap <= 10c", .03, .30, .10),
                                  ("Middle 30-70c, gap <= 10c", .30, .70, .10)):
            L.append(f"| {name} | " + " | ".join(summ(bets(x, h, lo, hi, gap)) for h in (72, 24, 6, 1)) + " |")
        L.append("")
    L += ["Read with care: one bet per market per strategy and time; markets in one event are related, which the 'loser' figure allows for. "
          "Wide gaps mean the 5c-gap versions often have few bets."]
    open(os.path.join(OUT, "econcc_report.md"), "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    report() if sys.argv[1] == "report" else collect(int(sys.argv[1]), int(sys.argv[2]))
