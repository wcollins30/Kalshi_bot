"""Live PAPER trader #2 for rain: "no rain" favorites with a storm filter. No keys, no orders.
Runs next to the favorite trader (scanner/favorite_paper.py) without touching it.

History: this file first traded a forecast model that chose either side at any price. Its Dec 4 backtest
(scanner/out/rain_model_report.md) lost 6.7%: the market predicts rain better than the model. A storm
filter on the simple rule did best (Sep-Dec test, 1,134 bets, +3.3% vs +2.1% unfiltered, October flat
instead of -3.2%), so that is what runs here now.

Rule: KXRAIN market 6-24h before close, buy NO ("no rain") at 70-98c with the bid-ask gap <= 5c, only if
the day-before forecast's max hourly chance of rain is under 50% AND fewer than 2 of the 5 weather models
(best_match, GFS, ECMWF, ICON, GEM) forecast 0.5 mm+. Same forecast inputs as the backtest (cached 6h).
$10 per bet, only if enough contracts sit at the price. Ledger scanner/live/rain_model_trades.csv,
summary scanner/live/rain_model_summary.md."""
import csv, datetime as dt, json, math, os, sys, time
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "..", "backtest")); sys.path.insert(0, os.path.join(H, "..", "gas"))
import weather_backtest as wb
from record_books import levels
from rain_forecast import STATIONS, parse_ticker
import size_log
from rain_features import daily_features, predict

MODEL = os.path.join(H, "out", "rain_model.json")
LEDGER = os.path.join(H, "live", "rain_model_trades.csv")
CACHE = os.path.join(H, "live", "rain_model_fc_cache.json")
FIELDS = ["opened", "ticker", "city", "day", "side", "price", "contracts", "fee", "cost", "qty_at_price", "spread", "hours_left",
          "no_rain_chance", "wet_models", "status", "result", "pnl", "settled"]
STAKE, MAX_GAP = 10.0, 0.05


def load_cache():
    try: return json.load(open(CACHE))
    except Exception: return {}


def feats_for(cache, code, day, now):
    key = f"{code}|{day}"; c = cache.get(key)
    if c and now.timestamp() - c["t"] < 6 * 3600: return c["f"]
    _, lat, lon = STATIONS[code]
    f = daily_features(lat, lon, day, day)
    vals = {k: (None if v != v else float(v)) for k, v in (f.iloc[0].to_dict().items() if len(f) else {})}
    cache[key] = dict(t=now.timestamp(), f=vals)
    return vals


def main():
    now = dt.datetime.now(dt.timezone.utc)
    led = list(csv.DictReader(open(LEDGER))) if os.path.exists(LEDGER) else []
    have = {r["ticker"] for r in led}
    n_set = 0
    for t in led:
        if t["status"] != "open": continue
        m = ((wb.kalshi(f"/markets/{t['ticker']}") or {}).get("market") or {})
        if m.get("result") in ("yes", "no"):
            won = (m["result"] == "yes") == (t["side"] == "YES"); c, p, fee = int(t["contracts"]), float(t["price"]), float(t["fee"])
            t.update(status="settled", result=m["result"], settled=now.isoformat(timespec="seconds"), pnl=round(c * ((1 - p) if won else -p) - fee, 2)); n_set += 1
    cache = load_cache(); new = []
    res = wb.kalshi("/markets", {"series_ticker": "KXRAIN", "status": "open", "limit": 1000})
    for m in (res or {}).get("markets", []) if res and "__error__" not in res else []:
        if m["ticker"] in have: continue
        p = parse_ticker(m["ticker"])
        if not p or p[0] not in STATIONS: continue
        try: hrs = (dt.datetime.fromisoformat(m["close_time"].replace("Z", "+00:00")) - now).total_seconds() / 3600
        except Exception: continue
        if not 6 <= hrs <= 24: continue
        ob = wb.kalshi(f"/markets/{m['ticker']}/orderbook", {"depth": 5}); time.sleep(0.03)
        book = (ob or {}).get("orderbook") or (ob or {}).get("orderbook_fp") or {}
        yb, nb = levels(book, "yes"), levels(book, "no")
        if not yb or not nb: continue
        ybid, ybq = yb[0]; nbid, nbq = nb[0]; yask = round(1 - nbid, 4)
        if yask - ybid > MAX_GAP: continue
        price, qty = round(1 - ybid, 4), ybq
        if not 0.70 <= price <= 0.98: continue
        try: f = feats_for(cache, p[0], p[1].isoformat(), now)
        except Exception as ex: print("forecast failed", m["ticker"], ex); continue
        pop = f.get("best_match_pop_max")
        mms = [f.get(f"{k}_mm") for k in ("best_match", "gfs_seamless", "ecmwf_ifs025", "icon_seamless", "gem_seamless")]
        mms = [v for v in mms if v is not None]
        if pop is None or len(mms) < 3: continue
        wet = sum(1 for v in mms if math.expm1(v) >= 0.5)
        if pop >= 0.5 or wet >= 2: continue
        c = max(int(STAKE // price), 1); fee = wb.taker_fee(c, price, 0.07)
        if qty < c: continue
        side, e, pw = "NO", wet, round(1 - pop, 3)
        new.append(dict(opened=now.isoformat(timespec="seconds"), ticker=m["ticker"], city=p[0], day=p[1].isoformat(), side=side,
                        price=price, contracts=c, fee=fee, cost=round(c * price + fee, 2), qty_at_price=qty,
                        spread=round(yask - ybid, 4), hours_left=round(hrs, 1), no_rain_chance=pw, wet_models=e,
                        status="open", result="", pnl="", settled=""))
        size_log.log_entry("storm", m, side, price, yb, nb, now)
        have.add(m["ticker"])
    led += new
    os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
    with open(LEDGER, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS); w.writeheader(); w.writerows(led)
    json.dump({k: v for k, v in cache.items() if now.timestamp() - v["t"] < 2 * 86400}, open(CACHE, "w"))
    done = [t for t in led if t["status"] == "settled"]
    L = ["# Rain, 'no rain' with storm filter: PAPER results", "",
         f"Updated {now.isoformat(timespec='minutes')}. $10 per bet, live prices; skips days with a 50%+ rain chance or 2+ wet models.", ""]
    if done:
        pnl = sum(float(t["pnl"]) for t in done); cost = sum(float(t["cost"]) for t in done)
        L.append(f"- Settled: {len(done)} bets, won {sum(float(t['pnl']) > 0 for t in done)}, P&L ${pnl:,.2f} ({pnl / cost * 100:+.1f}%)")
        for side, label in (("YES", "rain"), ("NO", "no rain")):
            xs = [t for t in done if t["side"] == side]
            if xs: L.append(f"  - '{label}' bets: {len(xs)}, won {sum(float(t['pnl']) > 0 for t in xs)}, P&L ${sum(float(t['pnl']) for t in xs):,.2f}")
    else:
        L.append("- No settled bets yet.")
    L.append(f"- Open: {sum(t['status'] == 'open' for t in led)}")
    open(os.path.join(H, "live", "rain_model_summary.md"), "w").write("\n".join(L) + "\n")
    print(f"rain storm-filter paper: settled {n_set}, opened {len(new)}")


if __name__ == "__main__":
    main()
