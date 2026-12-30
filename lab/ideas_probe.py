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
while off < 90000:
    m = get(G + "/markets", active="true", closed="false", limit=500, offset=off).get("markets") or []; al += m
    if not m: break
    off += len(m); time.sleep(.1)
print("Polymarket US open markets:", len(al)); lg = lambda m: ",".join(sorted({(t.get("league") or {}).get("name") or t.get("label") or "" for t in m.get("tags") or []}))[:60]
q = lambda m, k: (m.get(k) or {}).get("value")
def show(m): print("  ", json.dumps(dict(slug=m["slug"], q=m.get("question"), type=m.get("sportsMarketType"), game=m.get("gameStartTime"), end=m.get("endDate"), bid=q(m, "bestBidQuote"), ask=q(m, "bestAskQuote"), vol=m.get("volume24hr"), sides=[(s.get("description"), s.get("long"), s.get("price"), (s.get("team") or {}).get("abbreviation"), (s.get("team") or {}).get("name")) for s in m.get("marketSides") or []])))
w = [m for m in al if m["slug"].startswith("aec-")]; print("winner markets by league:", collections.Counter(m["slug"].split("-")[1] for m in w)); print("types:", collections.Counter((m["slug"].split("-")[1], m.get("sportsMarketType")) for m in w))
for L in ("nba", "nfl", "nhl", "cbb", "cfb", "atp", "wta", "ufc"):
    x = sorted([m for m in w if m["slug"].split("-")[1] == L and (m.get("gameStartTime") or "") >= "2026-12-30"], key=lambda m: m.get("gameStartTime") or ""); print("==", L, len(x), "ahead;", sum(bool(q(m, "bestBidQuote") and q(m, "bestAskQuote")) for m in x), "with both prices"); [show(m) for m in x[:5]]
    if L == "nba" and x: b = get(G + f"/markets/{x[0]['slug']}/book"); print("BOOK", json.dumps(b)[:900]); print("BBO", json.dumps(get(G + f"/markets/{x[0]['slug']}/bbo"))[:500]); print("RULES", (x[0].get("description") or "")[:1500])
f = get(G + "/markets", active="true", closed="false", limit=500, marketTypes="basketball_team_full_game_winner").get("markets") or []; print("filter marketTypes works:", len(f), collections.Counter(m.get("sportsMarketType") for m in f))
f = get(G + "/markets", active="true", closed="false", limit=5, slug=[m["slug"] for m in w[:3]]).get("markets") or []; print("filter slug works:", [m["slug"] for m in f])
print("== temperature"); t = [m for m in al if m["slug"].startswith("tc-temp")]; print(collections.Counter("-".join(m["slug"].split("-")[2:6]) for m in t)); [show(m) for m in t[2:9]]; print("RULES", (t[0].get("description") or "")[:1200]) if t else None
c = [m for m in al if m.get("category") == "crypto"]; print("== crypto kinds", collections.Counter("-".join(x for x in m["slug"].split("-") if not any(ch.isdigit() for ch in x)) for m in c).most_common(60)); print("short windows:", collections.Counter(str((m.get("assetPriceTerms") or {}).get("horizon")) for m in c)); soon = sorted([m for m in c if m.get("endDate")], key=lambda m: m["endDate"])[:8]; [show(m) for m in soon]
[print("  terms", m["slug"], json.dumps(m.get("assetPriceTerms"))[:500]) for m in soon[:3]]
now = int(time.time())
for s in ("KXBTC15M", "KXBTCD", "KXBTC", "KXETHD", "KXSOLD", "KXNBAGAME", "KXNCAAMBGAME", "KXNHLGAME", "KXHIGHNY", "KXHIGHCHI", "KXHIGHMIA", "KXHIGHLAX", "KXHIGHDEN"):
    e = get(K + "/events", series_ticker=s, status="open", with_nested_markets="true", limit=100).get("events") or []; print("==", s, "open events", len(e))
    for v in e[:3]:
        ms = v.get("markets") or []; print("  ", v["event_ticker"], v.get("title"), len(ms), "markets"); [print("     ", m["ticker"], m.get("yes_sub_title"), m.get("strike_type"), m.get("floor_strike"), m.get("yes_bid_dollars"), m.get("yes_ask_dollars"), m.get("close_time")) for m in ms[len(ms) // 2:len(ms) // 2 + 2]]
    if e and s in ("KXBTC15M", "KXBTCD", "KXHIGHNY"): print("   rules:", e[0]["markets"][0].get("rules_primary"), "|", (e[0]["markets"][0].get("rules_secondary") or "")[:700])
