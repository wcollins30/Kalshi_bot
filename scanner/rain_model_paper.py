"""Live PAPER trader #2 for rain: the forecast model chooses the bets (either side, any price 5-97c).
Runs next to the favorite trader (scanner/favorite_paper.py) without touching it. No keys, no orders.

Every run: for each open KXRAIN market 6-24h before close, not yet bet: read the order book, get the
day-before forecasts (same inputs as the backtest; cached 6h), compute the model's chance of rain
(scanner/out/rain_model.json), and paper-buy the side whose edge after fees is >= the model's edge setting.
$10 per bet, only if enough contracts sit at the price. Ledger scanner/live/rain_model_trades.csv,
summary scanner/live/rain_model_summary.md."""
import csv, datetime as dt, json, os, sys, time
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "..", "backtest")); sys.path.insert(0, os.path.join(H, "..", "gas"))
import weather_backtest as wb
from record_books import levels
from rain_forecast import STATIONS, parse_ticker
from rain_features import daily_features, predict

MODEL = os.path.join(H, "out", "rain_model.json")
LEDGER = os.path.join(H, "live", "rain_model_trades.csv")
CACHE = os.path.join(H, "live", "rain_model_fc_cache.json")
FIELDS = ["opened", "ticker", "city", "day", "side", "price", "contracts", "fee", "cost", "qty_at_price", "spread", "hours_left",
          "model_p", "edge", "status", "result", "pnl", "settled"]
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
    if not os.path.exists(MODEL): print("rain model: no model yet"); return
    model = json.load(open(MODEL)); edge_min = model["edge"]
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
        try: pr = predict(model, feats_for(cache, p[0], p[1].isoformat(), now))
        except Exception as e: print("forecast failed", m["ticker"], e); continue
        if pr is None: continue
        best = None
        for side, price, qty, pw in (("YES", yask, nbq, pr), ("NO", round(1 - ybid, 4), ybq, 1 - pr)):
            if not 0.05 <= price <= 0.97: continue
            c = max(int(STAKE // price), 1); fee = wb.taker_fee(c, price, 0.07)
            e = (pw - price - fee / c) / price
            if e >= edge_min and qty >= c and (best is None or e > best[0]): best = (e, side, price, qty, c, fee, pw)
        if not best: continue
        e, side, price, qty, c, fee, pw = best
        new.append(dict(opened=now.isoformat(timespec="seconds"), ticker=m["ticker"], city=p[0], day=p[1].isoformat(), side=side,
                        price=price, contracts=c, fee=fee, cost=round(c * price + fee, 2), qty_at_price=qty,
                        spread=round(yask - ybid, 4), hours_left=round(hrs, 1), model_p=round(pw, 3), edge=round(e, 3),
                        status="open", result="", pnl="", settled=""))
        have.add(m["ticker"])
    led += new
    os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
    with open(LEDGER, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS); w.writeheader(); w.writerows(led)
    json.dump({k: v for k, v in cache.items() if now.timestamp() - v["t"] < 2 * 86400}, open(CACHE, "w"))
    done = [t for t in led if t["status"] == "settled"]
    L = ["# Rain model (forecast picks the bets): PAPER results", "",
         f"Updated {now.isoformat(timespec='minutes')}. $10 per bet, live prices, edge {int(edge_min * 100)}%+ after fees. "
         f"Model trained through {model.get('trained_through')} on {model.get('n')} markets.", ""]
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
    print(f"rain model paper: settled {n_set}, opened {len(new)}")


if __name__ == "__main__":
    main()
