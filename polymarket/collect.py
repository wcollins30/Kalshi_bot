"""Polymarket trader persistence data (public data API v2, no keys).
1. Top wallets by all-time VOLUME (not profit, so we don't pre-select recent winners).
2. Each wallet's daily P&L series (/v2/user-pnl, interval=all, fidelity=1d).
Outputs polymarket/out/wallets.csv and polymarket/out/pnl_daily.csv.gz"""
import csv, gzip, json, os, sys, time
import requests

API = "https://data-api.polymarket.com/v2"
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "out")
S = requests.Session(); S.headers["User-Agent"] = "polymarket-research/0.1 (paper study)"

def get(path, params, tries=6):
    for i in range(tries):
        try:
            r = S.get(API + path, params=params, timeout=40)
            if r.status_code in (429, 503) or r.status_code >= 500:
                time.sleep(float(r.headers.get("Retry-After") or (2 + 2 * i))); continue
            if r.status_code >= 400:
                print("  http", r.status_code, path, str(params)[:100], r.text[:200], flush=True); return None
            return r.json()
        except Exception as e:
            print("  retry", e, flush=True); time.sleep(1 + i)
    return None

def main(n):
    os.makedirs(OUT, exist_ok=True)
    res = get("/leaderboard", {"time_period": "all", "sort_by": "VOLUME", "limit": n}) or {}
    ws = res.get("data") or []
    print(f"wallets: {len(ws)}; sample: {json.dumps(ws[:1])[:300]}", flush=True)
    with open(os.path.join(OUT, "wallets.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["rank", "user_id", "user_name", "pnl", "volume", "verified"], extrasaction="ignore")
        w.writeheader(); w.writerows(ws)
    keys = ["timestamp", "realized_pnl", "economic_pnl", "unrealized_pnl", "trade_pnl", "settled_pnl", "volume_usdc", "trade_count", "fees", "maker_rebate", "realized_lp_pnl", "reward_income"]
    t0 = time.time(); n_ok = 0
    with gzip.open(os.path.join(OUT, "pnl_daily.csv.gz"), "wt", newline="") as fh:
        w = csv.writer(fh); w.writerow(["wallet"] + keys)
        for i, x in enumerate(ws):
            r = get("/user-pnl", {"user": x["user_id"], "interval": "all", "fidelity": "1d"})
            pts = ((r or {}).get("data") or {}).get("points") or []
            if i == 0: print("first series sample:", json.dumps(pts[:2])[:600], json.dumps(pts[-1:])[:400], flush=True)
            for p in pts: w.writerow([x["user_id"]] + [p.get(k) for k in keys])
            n_ok += bool(pts); time.sleep(0.15)
            if i % 100 == 0: print(f"  {i}/{len(ws)} ({n_ok} with data) {(time.time()-t0)/60:.1f} min", flush=True)
    print(f"done: {n_ok} wallets with P&L series")

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 1000)
