"""Does Kalshi's daily rain market lag the official weather station? Paper only: public data, no keys, no orders.

Rules and marks were fixed Dec 23, 2026, before seeing results. Don't tune them to the results.
Signal: the first airport report (METAR, from the Iowa Environmental Mesonet) at the settlement station with 0.01 inch+ in
        its hourly rain total, inside the climate day (midnight-midnight STANDARD time, as NWS settles it). The first hour
        of the day is skipped because that report can include rain from the day before.
Trade:  buy "rain" (YES) at the ask 5 or 15 minutes after the report time, if the ask is 97c or less.
        5 min = a fast bot. 15 min = about what the current bot loop can do.
Marks:  PASS = 100+ bets and profit after fees in both the first 60% and the last 40% of dates. STRONG = PASS + t >= 2 in both (by day)."""
import csv, datetime as dt, glob, io, math, os, re, sys, time
import pandas as pd, requests

H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, "..")
sys.path[:0] = [os.path.join(ROOT, "scanner"), os.path.join(ROOT, "backtest")]
from rain_forecast import STATIONS, UA
import weather_backtest as wb

STD = {**dict.fromkeys("ATL BOS CLE CMH DC DTW EWR IND LEX MIA NYC ORL PHIL PIT PVD SDF TPA TTN WPB".split(), -5),
       **dict.fromkeys("AUS CHI CLL DAL HOU MIN MKE NOLA OKC SATX SGF STL".split(), -6),
       **dict.fromkeys("ABQ DEN PHX".split(), -7), **dict.fromkeys("LAX LV SAN SEA SFO".split(), -8)}
DELAYS = (0, 5, 10, 15, 30, 60, 120); STAKE, MAX_ASK, MIN_BETS = 10, .97, 100
UTC = dt.timezone.utc


def markets():
    q = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(os.path.join(ROOT, "scanner/out/rain_quotes_*.csv")))]).drop_duplicates("ticker")
    return q[q.result.isin(["yes", "no"]) & q.city.isin(STATIONS)][["ticker", "city", "day", "close", "result"]]


def reports(station, first, last):
    """[(UTC time, inches in the hourly total)] for routine and special reports."""
    p = dict(station=station, data="p01i", tz="Etc/UTC", format="onlycomma", latlon="no", elev="no", missing="M", trace="0.0001",
             year1=first.year, month1=first.month, day1=first.day, year2=last.year, month2=last.month, day2=last.day, report_type=["3", "4"])
    for k in range(5):
        try:
            r = requests.get("https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py", params=p, headers=UA, timeout=120)
            if r.status_code == 200 and r.text.startswith("station"):
                out = []
                for x in csv.DictReader(io.StringIO(r.text)):
                    if x["p01i"] not in ("M", "", None): out.append((dt.datetime.strptime(x["valid"], "%Y-%m-%d %H:%M").replace(tzinfo=UTC), float(x["p01i"])))
                return sorted(out)
            print(station, r.status_code, r.text[:150].replace("\n", " "))
        except Exception as e: print(station, type(e).__name__)
        time.sleep(10 * (k + 1))
    return None


def quotes(ticker, start, end):
    p = {"start_ts": start, "end_ts": end, "period_interval": 1}
    for path in (f"/series/KXRAIN/markets/{ticker}/candlesticks", f"/historical/markets/{ticker}/candlesticks"):
        res = wb.kalshi(path, p)
        if not res or "__error__" in res: continue
        out = []
        for c in res.get("candlesticks") or []:
            v = [wb.to_dollars(wb.pick(x, "close_dollars", "close") if isinstance(x, dict) else x) for x in (c.get("yes_bid"), c.get("yes_ask"))]
            if c.get("end_period_ts"): out.append((int(c["end_period_ts"]), *v, float(wb.pick(c, "volume_fp", "volume") or 0)))
        if out: return sorted(out)
    return []


def score(x):
    if not len(x): return 0, float("nan"), float("nan")
    d = x.groupby("day")[["pnl", "cost"]].sum(); m = len(d); r = d.pnl.sum() / d.cost.sum()
    se = math.sqrt(((d.pnl - r * d.cost) ** 2).sum() * m / (m - 1)) / d.cost.sum() if m > 4 else 0
    return len(x), r, r / se if se else float("nan")


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    M = markets(); out_dir = os.path.join(H, "out"); os.makedirs(out_dir, exist_ok=True)
    first, last = dt.date.fromisoformat(M.day.min()), dt.date.fromisoformat(M.day.max())
    cities = sorted(M.city.unique())[:limit or None]; rows, noobs, nodata = [], [], 0
    for city in cities:
        ob = reports(STATIONS[city][0], first, last + dt.timedelta(days=2)); time.sleep(2)
        if not ob: noobs.append(city); continue
        n = 0
        for m in M[M.city == city].itertuples():
            if limit and n >= 8: break
            d0 = dt.datetime.fromisoformat(m.day).replace(tzinfo=UTC) - dt.timedelta(hours=STD[city])
            day = [o for o in ob if d0 + dt.timedelta(minutes=60) <= o[0] < d0 + dt.timedelta(hours=24)]
            if len(day) < 12: nodata += 1; continue
            hit = next((t for t, v in day if v >= .01), None)
            row = dict(ticker=m.ticker, city=city, day=m.day, result=m.result, signal=hit.isoformat() if hit else "", reports=len(day))
            if hit and hit.timestamp() < m.close:
                n += 1; s = int(hit.timestamp()); cs = quotes(m.ticker, s - 3 * 3600, min(int(m.close), s + 3 * 3600)); time.sleep(.05)
                for k in DELAYS:
                    past = [c for c in cs if c[0] <= s + k * 60]
                    if past and s + k * 60 < m.close: row[f"bid{k}"], row[f"ask{k}"] = past[-1][1:3]
                b4 = [c for c in cs if c[0] <= s - 3600]
                if b4: row["ask_1h_before"] = b4[-1][2]
                row["vol_5_30"] = sum(c[3] for c in cs if s + 300 < c[0] <= s + 1800)
            rows.append(row)
        print(city, "signals", n, flush=True)
    R = pd.DataFrame(rows); R.to_csv(os.path.join(out_dir, "signals.csv"), index=False)
    S = R[R.signal != ""]; D = R[R.signal == ""]
    L = ["# Rain already fell: does the market lag the station?", "", f"{len(R)} market-days, {len(S)} with measured rain at the station. "
         f"After a signal the market settled \"rain\" {(S.result == 'yes').mean():.1%} of the time; with no signal, {(D.result == 'yes').mean():.1%}. "
         f"Days without enough reports: {nodata}. Cities without data: {', '.join(noobs) or 'none'}.", "",
         "## Price of \"rain\" around the first report", "| Minutes after | Markets | Median ask | Share at 97c or less |", "|---|---|---|---|"]
    for k in ["_1h_before", *DELAYS]:
        c = f"ask{k}"
        if c in S:
            a = S[c].dropna(); L.append(f"| {'60 before' if k == '_1h_before' else k} | {len(a)} | {a.median() * 100:.0f}c | {(a <= .97).mean():.0%} |")
    d = pd.to_datetime(R.day); cut = d.min() + (d.max() - d.min()) * .6
    L += ["", "## Buying \"rain\" at the ask (97c or less), $10 a bet, after fees", "| Delay | Early bets | Return | t | Later bets | Return | t | Won | P&L | Verdict |", "|" + "---|" * 10]
    for k in DELAYS:
        if f"ask{k}" not in S: continue
        x = S[S[f"ask{k}"].between(.02, MAX_ASK)].copy(); p = x[f"ask{k}"]; n = (STAKE / p).astype(int)
        fee = (.07 * n * p * (1 - p) * 100).round(6).map(math.ceil) / 100
        x["cost"] = n * p + fee; x["pnl"] = n * (x.result == "yes") - x.cost; e = pd.to_datetime(x.day) <= cut
        (n1, r1, t1), (n2, r2, t2) = score(x[e]), score(x[~e])
        v = "too few" if min(n1, n2) < MIN_BETS else "STRONG" if min(r1, r2) > 0 and min(t1, t2) >= 2 else "PASS" if min(r1, r2) > 0 else "fail"
        if k not in (5, 15): v += " (info only)"
        L.append(f"| {k} min | {n1} | {r1:+.1%} | {t1:+.1f} | {n2} | {r2:+.1%} | {t2:+.1f} | {(x.result == 'yes').mean():.0%} | ${x.pnl.sum():+,.0f} | {v} |")
    if "vol_5_30" in S: L += ["", f"Median contracts traded 5-30 minutes after the report: {S.vol_5_30.median():.0f}. Fills are assumed at the quoted ask; the size offered there is not in this data. Reports also reach the public a few minutes after their time stamp."]
    open(os.path.join(out_dir, "report.md"), "w").write("\n".join(L) + "\n"); print("\n".join(L))
    if len(S) < 5 or not any(c.startswith("ask") for c in S): sys.exit("no usable signals or prices")


if __name__ == "__main__": main()
