"""Polymarket market finder (public Gamma API, no keys). Flags candidate bets in politics/elections/world markets.
Writes polymarket/ideas/latest.md (+ dated CSV). A human-plus-Claude review decides what's actually a good bet."""
import csv, datetime as dt, json, os, time
import requests
G = "https://gamma-api.polymarket.com"
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "ideas")
S = requests.Session(); S.headers["User-Agent"] = "polymarket-research/0.1"
TAGS = ["politics", "elections", "us-politics", "geopolitics", "world", "trump", "congress", "global-elections"]
now = dt.datetime.now(dt.timezone.utc)

def get(path, params, tries=5):
    for i in range(tries):
        try:
            r = S.get(G + path, params=params, timeout=40)
            if r.status_code == 429 or r.status_code >= 500: time.sleep(2 + 2 * i); continue
            if r.status_code >= 400: print("http", r.status_code, path, params, r.text[:150]); return None
            return r.json()
        except Exception as e: print("retry", e); time.sleep(1 + i)

def f(x):
    try: return float(x)
    except (TypeError, ValueError): return None

events = {}
for tag in TAGS:
    for off in range(0, 3000, 100):
        res = get("/events", {"closed": "false", "active": "true", "tag_slug": tag, "limit": 100, "offset": off})
        if not res: break
        for e in res: events[e["id"]] = e
        if len(res) < 100: break
        time.sleep(0.2)
print("events:", len(events))

rows, multi = [], []
for e in events.values():
    ms = [m for m in e.get("markets") or [] if not m.get("closed") and m.get("active", True)]
    if not ms: continue
    for m in ms:
        try: prices = [float(x) for x in json.loads(m.get("outcomePrices") or "[]")]
        except Exception: prices = []
        bb, ba = f(m.get("bestBid")), f(m.get("bestAsk"))
        if bb is None or ba is None or ba <= 0: continue
        end = m.get("endDate") or e.get("endDate")
        try: days = (dt.datetime.fromisoformat(end.replace("Z", "+00:00")) - now).total_seconds() / 86400
        except Exception: days = None
        rows.append(dict(event=e.get("title"), question=m.get("question"), slug=e.get("slug"), market_slug=m.get("slug"),
                         yes_bid=bb, yes_ask=ba, spread=round(ba - bb, 3), mid=round((ba + bb) / 2, 3), days=None if days is None else round(days, 1),
                         vol24=round(f(m.get("volume24hr")) or 0), volume=round(f(m.get("volume")) or 0), liquidity=round(f(m.get("liquidity")) or 0),
                         d1=f(m.get("oneDayPriceChange")) or 0.0, w1=f(m.get("oneWeekPriceChange")) or 0.0, neg_risk=bool(m.get("negRisk")),
                         n_in_event=len(ms)))
    if e.get("negRisk") and len(ms) >= 3:
        asks = [f(m.get("bestAsk")) for m in ms]; bids = [f(m.get("bestBid")) for m in ms]
        if None in asks or None in bids: continue
        multi.append(dict(event=e.get("title"), slug=e.get("slug"), n=len(ms), sum_yes_ask=round(sum(asks), 3), sum_yes_bid=round(sum(bids), 3),
                          liquidity=round(f(e.get("liquidity")) or 0), vol24=round(f(e.get("volume24hr")) or 0)))
print("open markets:", len(rows))

ok = lambda r: r["spread"] <= 0.04 and r["liquidity"] >= 2000
fav = [r for r in rows if ok(r) and r["days"] is not None and 2 <= r["days"] <= 75 and (0.80 <= r["mid"] <= 0.97 or 0.03 <= r["mid"] <= 0.20)]
for r in fav:
    r["fav_side"] = "YES" if r["mid"] >= 0.5 else "NO"; r["fav_price"] = r["yes_ask"] if r["mid"] >= 0.5 else round(1 - r["yes_bid"], 3)
fav.sort(key=lambda r: (-(r["liquidity"] < 250000), r["days"]))
moves = sorted([r for r in rows if ok(r) and (abs(r["d1"]) >= 0.10 or abs(r["w1"]) >= 0.20) and r["vol24"] >= 1000], key=lambda r: -abs(r["d1"]) - abs(r["w1"]) / 2)
over = sorted([m for m in multi if m["sum_yes_ask"] < 0.995 or m["sum_yes_bid"] > 1.005], key=lambda m: -abs(m["sum_yes_ask"] - 1))
longs = sorted([r for r in rows if ok(r) and r["neg_risk"] and r["n_in_event"] >= 5 and 0.03 <= r["mid"] <= 0.12 and r["days"] and r["days"] <= 120], key=lambda r: -r["liquidity"])

os.makedirs(OUT, exist_ok=True)
stamp = now.strftime("%Y-%m-%d")
with open(os.path.join(OUT, f"markets_{stamp}.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]) + ["fav_side", "fav_price"], restval=""); w.writeheader(); w.writerows(rows)
L = [f"# Polymarket idea scan — {now.strftime('%Y-%m-%d %H:%M')} UTC", "", f"{len(events)} events, {len(rows)} open markets (politics, elections, world). Candidates only: each needs research before it's a bet.", ""]
L += ["## 1. Favorites in quieter markets (80-97c side, spread <= 4c, settles in 2-75 days)", "", "| Market | Favored side | Price | Spread | Days left | Liquidity | 24h vol | 1-week move |", "|---|---|---|---|---|---|---|---|"]
L += [f"| {r['question'][:90]} | {r['fav_side']} | {r['fav_price']*100:.0f}c | {r['spread']*100:.0f}c | {r['days']:.0f} | ${r['liquidity']:,} | ${r['vol24']:,} | {r['w1']*100:+.0f}c |" for r in fav[:60]]
L += ["", "## 2. Big recent moves (check the news behind them)", "", "| Market | Yes price | 1-day | 1-week | 24h vol | Days left |", "|---|---|---|---|---|---|"]
L += [f"| {r['question'][:90]} | {r['mid']*100:.0f}c | {r['d1']*100:+.0f}c | {r['w1']*100:+.0f}c | ${r['vol24']:,} | {r['days'] if r['days'] is not None else '?'} |" for r in moves[:40]]
L += ["", "## 3. Multi-candidate markets whose prices don't add to $1", "", "Sum of Yes asks below $1 = buying every Yes costs less than the guaranteed $1 payout. Sum of Yes bids above $1 = the field is collectively overpriced.", "",
      "| Event | Outcomes | Sum of Yes asks | Sum of Yes bids | Liquidity |", "|---|---|---|---|---|"]
L += [f"| {m['event'][:80]} | {m['n']} | {m['sum_yes_ask']:.3f} | {m['sum_yes_bid']:.3f} | ${m['liquidity']:,} |" for m in over[:30]]
L += ["", "## 4. Longshots in crowded fields (3-12c Yes; the No side is the favorite)", "", "| Market | Yes | Days left | Liquidity |", "|---|---|---|---|"]
L += [f"| {r['question'][:90]} | {r['mid']*100:.0f}c | {r['days']:.0f} | ${r['liquidity']:,} |" for r in longs[:30]]
open(os.path.join(OUT, "latest.md"), "w").write("\n".join(L) + "\n")
json.dump(dict(fav=fav[:80], moves=moves[:50], over=over[:40], longs=longs[:40]), open(os.path.join(OUT, "latest.json"), "w"), default=str)
print("\n".join(L[:12]))
