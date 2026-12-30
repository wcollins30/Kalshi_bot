"""Looks at what Polymarket US and Kalshi list right now, for ideas that need the server. Public data, no keys, nothing traded."""
import collections, json, time, requests
G = "https://gateway.polymarket.us/v1"; K = "https://external-api.kalshi.com/trade-api/v2"; S = requests.Session(); S.headers["User-Agent"] = "kalshi-paper-bot/ideas"
def get(u, **p):
    for k in range(4):
        r = S.get(u, params=p, timeout=40)
        if r.status_code == 200: return r.json()
        time.sleep(2 * (k + 1))
    print("FAILED", u, p, r.status_code, r.text[:200]); return {}
al, off = [], 0
while off < 40000:
    m = get(G + "/markets", active="true", closed="false", limit=500, offset=off).get("markets") or []; al += m
    if not m: break
    off += len(m); time.sleep(.1)
print("Polymarket US open markets:", len(al)); lg = lambda m: ",".join(sorted({(t.get("league") or {}).get("name") or t.get("label") or "" for t in m.get("tags") or []}))[:60]
print("by category:", collections.Counter(m.get("category") for m in al).most_common(20))
c = collections.Counter((m.get("category"), m.get("sportsMarketType") or m.get("marketType"), m["slug"].split("-")[0] + "-" + m["slug"].split("-")[1]) for m in al); print("by slug start:"); [print("  ", k, n) for k, n in c.most_common(90)]
q = lambda m, k: (m.get(k) or {}).get("value")
def show(m): print("  ", json.dumps(dict(slug=m["slug"], q=m.get("question"), t=m.get("title"), type=m.get("sportsMarketType"), game=m.get("gameStartTime"), end=m.get("endDate"), bid=q(m, "bestBidQuote"), ask=q(m, "bestAskQuote"), fee=m.get("feeCoefficient"), leagues=lg(m), sides=[(s.get("description"), s.get("long"), s.get("price"), (s.get("team") or {}).get("abbreviation"), (s.get("team") or {}).get("name")) for s in m.get("marketSides") or []], asset=m.get("assetPriceTerms"))))
low = lambda m: json.dumps([m["slug"], m.get("question"), m.get("title"), lg(m)]).lower()
for w in ("counter", "cs2", "valorant", "league of legends", "dota", "esport", "nba", "ncaab", "cbb", "nfl", "nhl", "tennis", "rain", "temperature"):
    x = [m for m in al if w in low(m)]; print(f"== '{w}':", len(x)); [show(m) for m in x[:3]]
g = [m for m in al if "MONEYLINE" in str(m.get("sportsMarketType"))]; print("== moneyline:", len(g)); [show(m) for m in sorted(g, key=lambda m: m.get("gameStartTime") or "9")[:25]]
a = [m for m in al if (m.get("assetPriceTerms") or {}).get("horizon")]; print("== asset horizons:", collections.Counter((m["assetPriceTerms"].get("asset"), m["assetPriceTerms"].get("horizon"), m["assetPriceTerms"].get("indexSymbol")) for m in a).most_common(60))
seen = set()
for m in a:
    h = (m["assetPriceTerms"].get("asset"), m["assetPriceTerms"].get("horizon"))
    if h[0] in ("BTC", "btc", "ETH") and h not in seen: seen.add(h); show(m); print("     rules:", (m.get("description") or "")[:500])
if g: b = get(G + f"/markets/{g[0]['slug']}/book"); print("== book sample", g[0]["slug"], json.dumps(b)[:700]); print("rules:", (g[0].get("description") or "")[:900])
now = int(time.time())
for s in ("KXBTC15M", "KXBTCD", "KXBTC", "KXETHD", "KXSOLD", "KXNBAGAME", "KXNCAAMBGAME", "KXNHLGAME", "KXCS2GAME"):
    e = get(K + "/events", series_ticker=s, status="open", with_nested_markets="true", limit=100).get("events") or []; print("==", s, "open events", len(e))
    for v in e[:3]:
        ms = v.get("markets") or []; print("  ", v["event_ticker"], v.get("title"), len(ms), "markets"); [print("     ", m["ticker"], m.get("yes_sub_title"), m.get("strike_type"), m.get("floor_strike"), m.get("yes_bid_dollars"), m.get("yes_ask_dollars"), m.get("close_time")) for m in ms[len(ms) // 2:len(ms) // 2 + 2]]
    if e and s in ("KXBTC15M", "KXBTCD"): print("   rules:", e[0]["markets"][0].get("rules_primary"), "|", (e[0]["markets"][0].get("rules_secondary") or "")[:700])
