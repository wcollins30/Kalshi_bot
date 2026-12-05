"""One tidy file of every Kalshi paper bet, for Will's Paper Trading Dashboard.
Combines the three live paper ledgers (favorite rule, gas, rain model) -> scanner/live/dashboard_trades.csv."""
import csv, os
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, "..")
SOURCES = [("Favorite rule", os.path.join(H, "live", "paper_trades.csv")),
           ("Gas trader", os.path.join(ROOT, "gas", "live", "paper_trades.csv")),
           ("Rain storm filter", os.path.join(H, "live", "rain_model_trades.csv")),
           ("Polymarket favorite", os.path.join(ROOT, "polymarket", "live", "paper_trades.csv"))]
NAMES = {"KXRAIN": "Rain", "KXTRUMPAPPROVE": "Trump approval", "KXTRUTHSOCIALD": "Truth Social", "KXDIESELD": "Diesel",
         "KXTSAD": "TSA daily", "KXTSAW": "TSA weekly", "KXAAAGASD": "Gas daily (national)", "KXAAAGASW": "Gas weekly",
         "KXRT": "Rotten Tomatoes", "KXHOUSERACE": "House races"}
FIELDS = ["system", "category", "opened", "settled", "ticker", "title", "side", "bet_on", "price", "contracts", "cost",
          "hours_left", "status", "result", "won", "pnl"]


def category(system, r):
    s = r.get("series") or ""
    if system == "Rain storm filter": return "Rain"
    if system == "Polymarket favorite": return "Polymarket: " + (r.get("category") or "other")
    if system == "Gas trader" and s.startswith("KXAAAGASCD"): return "Gas state change"
    return NAMES.get(s, s or "Other")


def main():
    out = []
    for system, path in SOURCES:
        if not os.path.exists(path): continue
        for r in csv.DictReader(open(path)):
            cat = category(system, r)
            title = r.get("title") or r.get("subtitle") or (f"Rain in {r.get('city')} on {r.get('day')}" if system == "Rain storm filter" else "")
            bet_on = ("Rain" if r["side"] == "YES" else "No rain") if cat == "Rain" else (r.get("outcome") or r["side"])
            if system == "Polymarket favorite":
                title = r.get("question") or title; r = dict(r, contracts=r.get("shares", ""), ticker=r.get("market_id", ""))
                won_pm = "" if r.get("status") != "settled" else ("1" if r.get("result") == r.get("outcome") else "0")
            settled = r.get("status") == "settled"
            won = "" if not settled else ("1" if (r.get("result") == "yes") == (r["side"] == "YES") else "0")
            if system == "Polymarket favorite": won = won_pm
            out.append(dict(system=system, category=cat, opened=r.get("opened", "")[:16], settled=(r.get("settled") or "")[:16],
                            ticker=r.get("ticker", ""), title=title[:120], side=r["side"], bet_on=bet_on, price=r.get("price", ""),
                            contracts=r.get("contracts", ""), cost=r.get("cost", ""), hours_left=r.get("hours_left", ""),
                            status=r.get("status", ""), result=r.get("result", ""), won=won, pnl=r.get("pnl", "") if settled else ""))
    out.sort(key=lambda r: r["opened"])
    with open(os.path.join(H, "live", "dashboard_trades.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS); w.writeheader(); w.writerows(out)
    print(f"dashboard export: {len(out)} bets")
    size_export()


SIZE_FIELDS = ["opened", "source", "ticker", "category", "bet_on", "signal_price", "best_depth_usd", "status", "won",
               "base_cost", "base_pnl"] + [f"{k}_{s}_{f}" for s in (25, 50, 100) for k in ("one", "split") for f in ("cost", "pnl", "avg")] \
              + ["entry_hours", "t12", "t6", "t2"]


def size_export():
    """Tidy copy of the bet-size / timing side test (scanner/live/size_log.csv) -> scanner/live/dashboard_size.csv."""
    src = os.path.join(H, "live", "size_log.csv")
    if not os.path.exists(src): return
    import math
    out = []
    for r in csv.DictReader(open(src)):
        settled = r.get("status") == "settled"
        won = (r.get("result") == "yes") == (r["side"] == "YES") if settled else None
        p = float(r["signal_price"]); c = max(int(10 // p), 1)
        fee = math.ceil(0.07 * c * p * (1 - p) * 100 - 1e-9) / 100
        row = dict(opened=r["opened"][:16], source=r["source"], ticker=r["ticker"],
                   category=NAMES.get(r["series"], r["series"]), bet_on=("Rain" if r["side"] == "YES" else "No rain") if r["series"] == "KXRAIN" else r["side"],
                   signal_price=p, best_depth_usd=r["best_depth_usd"], status=r["status"], won="" if won is None else int(won),
                   base_cost=round(c * p + fee, 2), base_pnl="" if won is None else round((c if won else 0) - (c * p + fee), 2),
                   entry_hours=r.get("entry_hours", ""), t12=r.get("t12", ""), t6=r.get("t6", ""), t2=r.get("t2", ""))
        for s in (25, 50, 100):
            for k in ("one", "split"):
                cc, cost = int(r[f"{k}_{s}_c"] or 0), float(r[f"{k}_{s}_cost"] or 0)
                row[f"{k}_{s}_cost"] = cost
                row[f"{k}_{s}_avg"] = round(cost / cc, 4) if cc else ""
                row[f"{k}_{s}_pnl"] = "" if won is None else round((cc if won else 0) - cost, 2)
        out.append(row)
    with open(os.path.join(H, "live", "dashboard_size.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=SIZE_FIELDS); w.writeheader(); w.writerows(out)
    print(f"dashboard size export: {len(out)} rows")


if __name__ == "__main__":
    main()
