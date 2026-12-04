"""Would a forecast veto have helped the rain favorite bets?

Takes every KXRAIN bet the favorite scanner found (scanner/out/fav*.csv; 70-98c, gap <= 5c, 1-24h before close),
looks up what the forecast said BEFORE the bet (Open-Meteo Previous Runs API, the model run from the day before,
so nothing from after the bet leaks in), and compares bets where the forecast agreed with the side we bought
against bets where it disagreed. Writes scanner/out/rain_forecast_report.md and scanner/out/rain_forecast_bets.csv."""
import glob, os, sys, time
import numpy as np, pandas as pd, requests

H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, "..")
sys.path.insert(0, os.path.join(ROOT, "scanner"))
from rain_forecast import STATIONS, parse_ticker

OUT = os.path.join(ROOT, "scanner", "out")


def load_bets():
    rows = []
    for f in glob.glob(os.path.join(OUT, "fav*.csv")):
        try: d = pd.read_csv(f, low_memory=False)
        except Exception: continue
        if "series" in d: rows.append(d[d.series.astype(str) == "KXRAIN"])
    a = pd.concat(rows).drop_duplicates(subset=["ticker", "hrs"])
    a = a[(a.price >= 0.70) & (a.price <= 0.98) & (a.gap <= 0.05) & (a.hrs <= 24)].copy()
    p = a.ticker.map(parse_ticker)
    a = a[p.notna()].copy(); p = p[p.notna()]
    a["city"] = [x[0] for x in p]; a["day"] = [x[1] for x in p]
    return a


def fetch_city(code, start, end):
    """Hourly day-before-run forecast for one station -> daily (pop max %, rain mm)."""
    _, lat, lon = STATIONS[code]
    base = dict(latitude=lat, longitude=lon, timezone="auto", start_date=str(start), end_date=str(end))
    for hourly in ("precipitation_previous_day1,precipitation_probability_previous_day1", "precipitation_previous_day1"):
        for k in range(3):
            try:
                r = requests.get("https://previous-runs-api.open-meteo.com/v1/forecast", params=dict(base, hourly=hourly), timeout=60)
                j = r.json()
                if "hourly" in j: break
                print(code, hourly, "error:", j.get("reason")); j = None; break
            except Exception as e:
                print(code, "retry", e); time.sleep(5); j = None
        if j and "hourly" in j:
            h = pd.DataFrame(j["hourly"]); h["day"] = pd.to_datetime(h.time).dt.date
            g = h.groupby("day")
            d = pd.DataFrame({"fc_mm": g["precipitation_previous_day1"].sum(min_count=1)})
            if "precipitation_probability_previous_day1" in h:
                d["fc_pop"] = g["precipitation_probability_previous_day1"].max()
            return d
    return pd.DataFrame()


def roi(x):
    return x.pnl.sum() / x.cost.sum() * 100 if len(x) else float("nan")


def chance_loser(x, n=4000, seed=1):
    """Share of bootstrap resamples where the group loses money (small = real edge, ~50% = noise)."""
    if len(x) < 5: return float("nan")
    rng = np.random.default_rng(seed); pnl, cost = x.pnl.to_numpy(), x.cost.to_numpy()
    idx = rng.integers(0, len(x), (n, len(x)))
    return float((pnl[idx].sum(1) < 0).mean() * 100)


def row(name, x):
    return f"| {name} | {len(x)} | {x.won.mean() * 100:.1f}% | {x.price.mean() * 100:.0f}c | ${x.pnl.sum():,.2f} | {roi(x):+.1f}% | {chance_loser(x):.0f}% |"


def main():
    a = load_bets()
    print(len(a), "bets,", a.city.nunique(), "cities", a.day.min(), "to", a.day.max())
    fc = []
    for code in sorted(a.city.unique()):
        if code not in STATIONS: print("no station for", code); continue
        d = fetch_city(code, a.day.min(), a.day.max()); time.sleep(1)
        if len(d): fc.append(d.assign(city=code).reset_index())
    fc = pd.concat(fc)
    a = a.merge(fc, on=["city", "day"], how="left")
    has_pop = "fc_pop" in a and a.fc_pop.notna().mean() > 0.5
    a["fc_rain"] = (a.fc_pop >= 50) if has_pop else (a.fc_mm >= 0.25)
    a["agree"] = np.where(a.side == "YES", a.fc_rain, ~a.fc_rain)
    a = a[a.fc_mm.notna()].copy()
    a.to_csv(os.path.join(OUT, "rain_forecast_bets.csv"), index=False)

    hdr = "| Group | Bets | Won | Avg price | P&L | Return | Chance it's a loser |\n|---|---|---|---|---|---|---|"
    L = ["# Rain bets vs the forecast (backtest)", "",
         f"{len(a)} past rain bets ({a.day.min()} to {a.day.max()}, {a.city.nunique()} cities), 70-98c, 1-24h before close, $10 each.",
         "Forecast = Open-Meteo model run from the day before the bet (no peeking). "
         + ("Forecast says rain when its chance of rain is 50%+." if has_pop else "No chance-of-rain history was available; forecast says rain when it predicts 0.25 mm+."),
         "", "## Agree vs disagree", "", hdr,
         row("All bets", a), row("Forecast agreed", a[a.agree]), row("Forecast disagreed (would be vetoed)", a[~a.agree]),
         row("'Rain' bets, agreed", a[(a.side == "YES") & a.agree]), row("'Rain' bets, disagreed", a[(a.side == "YES") & ~a.agree]),
         row("'No rain' bets, agreed", a[(a.side == "NO") & a.agree]), row("'No rain' bets, disagreed", a[(a.side == "NO") & ~a.agree]), ""]
    L += ["## By time before close (all bets / forecast agreed only)", "", "| Hours | All | Agreed only |", "|---|---|---|"]
    for h, x in a.groupby("hrs"):
        L.append(f"| {h} | {roi(x):+.1f}% ({len(x)}) | {roi(x[x.agree]):+.1f}% ({int(x.agree.sum())}) |")
    if has_pop:
        L += ["", "## Other veto cut-offs (chance of rain)", "",
              "Veto a 'rain' bet if the forecast chance is below T; veto a 'no rain' bet if it is above 100-T.", "",
              "| T | Bets kept | Return kept | Bets vetoed | Return vetoed |", "|---|---|---|---|---|"]
        for T in (20, 30, 40, 50, 60):
            veto = ((a.side == "YES") & (a.fc_pop < T)) | ((a.side == "NO") & (a.fc_pop > 100 - T))
            L.append(f"| {T}% | {(~veto).sum()} | {roi(a[~veto]):+.1f}% | {veto.sum()} | {roi(a[veto]):+.1f}% |")
    L += ["", "## Month by month (all / agreed only)", "", "| Month | All | Agreed only |", "|---|---|---|"]
    a["month"] = pd.to_datetime(a.day).dt.to_period("M")
    for mth, x in a.groupby("month"):
        L.append(f"| {mth} | {roi(x):+.1f}% ({len(x)}) | {roi(x[x.agree]):+.1f}% ({int(x.agree.sum())}) |")
    L += ["", "Read with care: one season of data (summer to early December). A veto only counts as real if the "
          "disagreed group loses clearly and the agreed group holds up month by month."]
    open(os.path.join(OUT, "rain_forecast_report.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
