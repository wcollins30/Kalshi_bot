"""Polymarket trader persistence data (public data API, no keys).
Stage 'wallets': top wallets by all-time VOLUME (not profit, to avoid picking on recent winners).
Stage 'positions' (sharded): each wallet's closed positions, newest first, back to --since.
Outputs polymarket/out/wallets.csv and polymarket/out/positions_<shard>.csv.gz"""
import argparse, csv, datetime as dt, gzip, os, sys, time
import requests

API = "https://data-api.polymarket.com"
H = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(H, "out")
S = requests.Session(); S.headers["User-Agent"] = "polymarket-research/0.1 (paper study)"

def get(path, params, tries=5):
    for i in range(tries):
        try:
            r = S.get(API + path, params=params, timeout=30)
            if r.status_code == 429 or r.status_code >= 500:
                time.sleep(float(r.headers.get("Retry-After", 2 + 2 * i))); continue
            if r.status_code >= 400:
                print("  http", r.status_code, path, str(params)[:120], r.text[:200], flush=True); return None
            return r.json()
        except Exception as e:
            time.sleep(1 + i); err = e
    print("  failed", path, params, flush=True); return None

def wallets(n):
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for off in range(0, min(n, 1000), 50):
        res = get("/v1/leaderboard", {"timePeriod": "ALL", "orderBy": "VOL", "limit": 50, "offset": off}) or []
        for r in res:
            rows.append(dict(wallet=r.get("proxyWallet"), name=r.get("userName"), vol_all=r.get("vol"), pnl_all=r.get("pnl"), rank_vol=r.get("rank")))
        time.sleep(0.2)
    # also record each wallet's current month pnl rank context (for reference only, not used to select)
    with open(os.path.join(OUT, "wallets.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(f"wallets: {len(rows)}")

def positions(shard, nshards, since, max_pages):
    ws = [r["wallet"] for r in csv.DictReader(open(os.path.join(OUT, "wallets.csv")))]
    mine = [w for i, w in enumerate(ws) if i % nshards == shard]
    cut = int(dt.datetime.fromisoformat(since).replace(tzinfo=dt.timezone.utc).timestamp())
    rows, t0 = [], time.time()
    for k, w in enumerate(mine):
        n, complete = 0, False
        for page in range(max_pages):
            res = get("/closed-positions", {"user": w, "limit": 50, "offset": page * 50, "sortBy": "TIMESTAMP", "sortDirection": "DESC"})
            if not res:
                complete = True; break
            for p in res:
                ts = int(p.get("timestamp") or 0)
                rows.append(dict(wallet=w, ts=ts, avg=p.get("avgPrice"), bought=p.get("totalBought"), pnl=p.get("realizedPnl"),
                                 cur=p.get("curPrice"), outcome=p.get("outcome"), event=p.get("eventSlug"), title=(p.get("title") or "")[:90],
                                 end=p.get("endDate")))
                n += 1
            if len(res) < 50 or int(res[-1].get("timestamp") or 0) < cut:
                complete = True; break
            time.sleep(0.08)
        rows.append(dict(wallet=w, ts=-1 if complete else -2, avg="", bought="", pnl="", cur="", outcome="", event="", title="__done__", end=""))
        if k % 10 == 0: print(f"  {k}/{len(mine)} wallets, {len(rows)} rows, {(time.time()-t0)/60:.0f} min", flush=True)
    os.makedirs(OUT, exist_ok=True)
    with gzip.open(os.path.join(OUT, f"positions_{shard}.csv.gz"), "wt", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["wallets", "positions"])
    ap.add_argument("--n", type=int, default=1000)
    ap.add_argument("--shard", type=int, default=0); ap.add_argument("--nshards", type=int, default=1)
    ap.add_argument("--since", default="2026-03-01"); ap.add_argument("--max-pages", type=int, default=120)
    a = ap.parse_args()
    wallets(a.n) if a.stage == "wallets" else positions(a.shard, a.nshards, a.since, a.max_pages)
