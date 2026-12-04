"""One tidy file of every Kalshi paper bet, for Will's Paper Trading Dashboard.
Combines the three live paper ledgers (favorite rule, gas, rain model) -> scanner/live/dashboard_trades.csv."""
import csv, os
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, "..")
SOURCES = [("Favorite rule", os.path.join(H, "live", "paper_trades.csv")),
           ("Gas trader", os.path.join(ROOT, "gas", "live", "paper_trades.csv")),
           ("Rain storm filter", os.path.join(H, "live", "rain_model_trades.csv"))]
NAMES = {"KXRAIN": "Rain", "KXTRUMPAPPROVE": "Trump approval", "KXTRUTHSOCIALD": "Truth Social", "KXDIESELD": "Diesel",
         "KXTSAD": "TSA daily", "KXTSAW": "TSA weekly", "KXAAAGASD": "Gas daily (national)", "KXAAAGASW": "Gas weekly",
         "KXRT": "Rotten Tomatoes", "KXHOUSERACE": "House races"}
FIELDS = ["system", "category", "opened", "settled", "ticker", "title", "side", "bet_on", "price", "contracts", "cost",
          "hours_left", "status", "result", "won", "pnl"]


def category(system, r):
    s = r.get("series") or ""
    if system == "Rain storm filter": return "Rain"
    if system == "Gas trader" and s.startswith("KXAAAGASCD"): return "Gas state change"
    return NAMES.get(s, s or "Other")


def main():
    out = []
    for system, path in SOURCES:
        if not os.path.exists(path): continue
        for r in csv.DictReader(open(path)):
            cat = category(system, r)
            title = r.get("title") or r.get("subtitle") or (f"Rain in {r.get('city')} on {r.get('day')}" if system == "Rain storm filter" else "")
            bet_on = ("Rain" if r["side"] == "YES" else "No rain") if cat == "Rain" else r["side"]
            settled = r.get("status") == "settled"
            won = "" if not settled else ("1" if (r.get("result") == "yes") == (r["side"] == "YES") else "0")
            out.append(dict(system=system, category=cat, opened=r.get("opened", "")[:16], settled=(r.get("settled") or "")[:16],
                            ticker=r.get("ticker", ""), title=title[:120], side=r["side"], bet_on=bet_on, price=r.get("price", ""),
                            contracts=r.get("contracts", ""), cost=r.get("cost", ""), hours_left=r.get("hours_left", ""),
                            status=r.get("status", ""), result=r.get("result", ""), won=won, pnl=r.get("pnl", "") if settled else ""))
    out.sort(key=lambda r: r["opened"])
    with open(os.path.join(H, "live", "dashboard_trades.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS); w.writeheader(); w.writerows(out)
    print(f"dashboard export: {len(out)} bets")


if __name__ == "__main__":
    main()
