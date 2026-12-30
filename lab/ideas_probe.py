"""Do the rules match? Reads the full terms of the Polymarket US coin, temperature and hockey markets. Public data only."""
import json, time, requests, collections
G = "https://gateway.polymarket.us/v1"; K = "https://external-api.kalshi.com/trade-api/v2"; S = requests.Session(); S.headers["User-Agent"] = "kalshi-paper-bot/ideas"
def get(u, **p):
    r = S.get(u, params=p, timeout=40); return r.json() if r.status_code == 200 else print("FAILED", u, p, r.status_code, r.text[:200]) or {}
def rows(**f):
    out = []
    while True:
        m = get(G + "/markets", active="true", closed="false", limit=500, offset=len(out), **f).get("markets") or []; out += m
        if len(m) < 500: return out
        time.sleep(.1)
v = lambda m, k: (m.get(k) or {}).get("value")
t0 = time.time(); c = rows(categories="crypto"); print("crypto:", len(c), "in", round(time.time() - t0, 1), "s")
seen = set()
for m in sorted(c, key=lambda m: m.get("endDate") or ""):
    a = m.get("assetPriceTerms") or {}; k = ((a.get("asset") or {}).get("symbol"), a.get("horizon"), a.get("marketType"))
    if k[0] not in ("btc",) or k in seen or k[1] in ("yearly", "monthly"): continue
    seen.add(k); a.pop("chart", None); print("\n##", m["slug"], "|", m.get("question"), "|", m.get("title"), "| bid", v(m, "bestBidQuote"), "ask", v(m, "bestAskQuote"), "| end", m.get("endDate")); print(json.dumps(a)[:900]); print("RULES:", (m.get("description") or "")[:1300])
print("\nhours listed:", collections.Counter(((m["assetPriceTerms"].get("asset") or {}).get("symbol"), m["assetPriceTerms"].get("windowEnd"), "two-sided" if v(m, "bestBidQuote") and v(m, "bestAskQuote") else "one-sided") for m in c if (m.get("assetPriceTerms") or {}).get("horizon") == "hourly" and "above" in m["slug"]))
t = rows(categories="climate"); t = [m for m in t if m["slug"].startswith("tc-temp-nychigh")]; [print(m["slug"], m.get("title"), v(m, "bestBidQuote"), v(m, "bestAskQuote")) for m in t[:12]]
t0 = time.time(); s = rows(categories="sports", gameId=""); print("sports listing:", len(s), round(time.time() - t0, 1), "s")
for lg in ("nhl", "cbb", "nba"):
    x = [m for m in s if m["slug"].startswith(f"aec-{lg}-") and "2026-12-3" in m["slug"]]; print("==", lg, len(x)); [print("  ", m["slug"], m.get("gameStartTime"), v(m, "bestBidQuote"), v(m, "bestAskQuote"), [((z.get("team") or {}).get("name"), (z.get("team") or {}).get("alias"), z.get("long"), z.get("description")) for z in m["marketSides"]]) for m in x[:40]]
for q in ("KXNHLGAME", "KXNCAAMBGAME", "KXNBAGAME", "KXNCAAFGAME", "KXNFLGAME"):
    e = get(K + "/events", series_ticker=q, status="open", with_nested_markets="true", limit=200).get("events") or []; print("==", q, len(e)); [print("  ", z["event_ticker"], [(m.get("yes_sub_title"), m.get("yes_bid_dollars"), m.get("yes_ask_dollars"), m.get("yes_ask_size_fp")) for m in z["markets"]]) for z in e if "DEC3" in z["event_ticker"]]
for q in ("KXHIGHNY", "KXHIGHCHI", "KXHIGHMIA", "KXHIGHLAX", "KXHIGHPHIL", "KXHIGHAUS", "KXHIGHTSFO", "KXHIGHTSEA", "KXHIGHTATL", "KXLOWTNYC", "KXLOWTCHI", "KXLOWTAUS"):
    e = get(K + "/events", series_ticker=q, status="open", with_nested_markets="true", limit=5).get("events") or []; print("==", q, [(z["event_ticker"], [(m["ticker"].split("-")[-1], m.get("strike_type"), m.get("floor_strike"), m.get("cap_strike"), m.get("yes_bid_dollars"), m.get("yes_ask_dollars")) for m in z["markets"]]) for z in e[:1]], (e[0]["markets"][0].get("rules_primary") or "")[:250] if e else "")
