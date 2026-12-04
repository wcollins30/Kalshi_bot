"""News-edge feed: Kalshi + Polymarket markets whose price moved a lot in the last 24 hours (politics, elections,
world, companies, economics, tech, health). Read by the "News edge" check every 3 hours, which researches the
best leads. Writes scanner/movers/latest.md and latest.csv. Data only; no orders."""
import csv, datetime as dt, json, os, sys, time
import requests
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "..", "backtest"))
import weather_backtest as wb

CATS = {"Politics", "Elections", "World", "Companies", "Economics", "Science and Technology", "Health", "Social"}
MIN_MOVE, MIN_VOL24 = 0.12, 500        # 12+ points in 24h, $500+ traded in 24h
OUT = os.path.join(H, "movers")


def px(m, k):
    return wb.to_dollars(wb.pick(m, f"{k}_dollars", k))


def num(v):
    try: return float(v)
    except (TypeError, ValueError): return 0.0


def kalshi_movers(n_series):
    seen = {}
    for r in csv.DictReader(open(os.path.join(H, "out", "series_all.csv"))):
        if r["category"] in CATS: seen.setdefault(r["series"], r)
    series = sorted(seen.values(), key=lambda r: -num(r["volume"]))[:n_series]
    out = []
    for r in series:
        res = wb.kalshi("/events", {"series_ticker": r["series"], "status": "open", "with_nested_markets": "true", "limit": 200})
        time.sleep(0.05)
        for e in (res or {}).get("events", []) if res and "__error__" not in res else []:
            for m in e.get("markets") or []:
                last, prev, bid, ask = px(m, "last_price"), px(m, "previous_price"), px(m, "yes_bid"), px(m, "yes_ask")
                vol24 = num(wb.pick(m, "volume_24h_fp", "volume_24h"))
                if last is None or prev is None or not prev: continue
                mv = last - prev
                if abs(mv) < MIN_MOVE or vol24 < MIN_VOL24: continue
                out.append(dict(venue="Kalshi", category=r["category"], event=(e.get("title") or "")[:120],
                                market=(m.get("yes_sub_title") or m.get("subtitle") or m.get("title") or "")[:100], ticker=m["ticker"],
                                now=last, day_ago=prev, move=round(mv, 3), bid=bid, ask=ask, vol24=round(vol24),
                                closes=(m.get("close_time") or "")[:10], url=f"https://kalshi.com/markets/{r['series'].lower()}"))
    return out


def poly_movers():
    G = "https://gamma-api.polymarket.com"; out = []
    for tag in ("politics", "elections", "geopolitics", "world", "business", "tech", "economy"):
        for off in range(0, 1500, 100):
            try: res = requests.get(G + "/markets", params={"closed": "false", "active": "true", "tag_slug": tag, "limit": 100,
                                                            "offset": off, "order": "volume24hr", "ascending": "false"}, timeout=40).json()
            except Exception: break
            if not isinstance(res, list) or not res: break
            for m in res:
                d1, v24 = num(m.get("oneDayPriceChange")), num(m.get("volume24hr"))
                if abs(d1) < MIN_MOVE or v24 < MIN_VOL24: continue
                try: now = float(json.loads(m.get("outcomePrices") or "[]")[0]) if isinstance(m.get("outcomePrices"), str) else None
                except Exception: now = None
                out.append(dict(venue="Polymarket", category=tag, event=(m.get("question") or "")[:120], market=(m.get("groupItemTitle") or "")[:100],
                                ticker=m.get("slug"), now=now, day_ago=(round(now - d1, 3) if now is not None else ""), move=round(d1, 3),
                                bid=m.get("bestBid"), ask=m.get("bestAsk"), vol24=round(v24), closes=(m.get("endDate") or "")[:10],
                                url=f"https://polymarket.com/market/{m.get('slug')}"))
            if len(res) < 100: break
    return out


def main(n_series=400):
    now = dt.datetime.now(dt.timezone.utc)
    rows = kalshi_movers(n_series) + poly_movers()
    seen = set(); rows = [r for r in rows if not (r["ticker"] in seen or seen.add(r["ticker"]))]
    rows.sort(key=lambda r: -abs(r["move"]))
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "latest.csv"), "w", newline="") as fh:
        if rows:
            w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    L = [f"# Big movers in the last 24h ({now.isoformat(timespec='minutes')})", "",
         f"{len(rows)} markets moved {int(MIN_MOVE * 100)}+ points with ${MIN_VOL24}+ traded in 24h. Price = chance of YES.", "",
         "| Venue | Category | Event | Market | Day ago | Now | Move | Bid/Ask | 24h vol | Closes |", "|---|---|---|---|---|---|---|---|---|---|"]
    f = lambda v: f"{float(v) * 100:.0f}c" if v not in (None, "") else "-"
    for r in rows[:80]:
        L.append(f"| {r['venue']} | {r['category']} | {r['event']} | {r['market']} | {f(r['day_ago'])} | {f(r['now'])} | "
                 f"{r['move'] * 100:+.0f} | {f(r['bid'])}/{f(r['ask'])} | ${r['vol24']:,} | {r['closes']} |")
    open(os.path.join(OUT, "latest.md"), "w").write("\n".join(L) + "\n")
    print(f"movers: {len(rows)}")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 400)
