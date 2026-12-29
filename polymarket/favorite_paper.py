"""Live PAPER trader: the Kalshi favorite rule, copied to Polymarket (independent venue check).
Same rule as scanner/favorite_paper.py: buy the side whose ask is 70-98c when the bid-ask gap is <= 5c,
1 to 24 hours before the market's end date, once per market, $10 per trade, only if enough shares sit at
that price. Crypto up/down / price markets are skipped (dead on Kalshi). Category comes from Polymarket's
fee type (politics, sports, ...). Fee is an estimate: shares x fee rate x min(p, 1-p) for taker fees.
Public APIs only (Gamma + CLOB), no keys, no orders.
Ledger: polymarket/live/paper_trades.csv  Summary: polymarket/live/paper_summary.md"""
import csv, datetime as dt, json, math, os, re, time
import requests

G, CLOB = "https://gamma-api.polymarket.com", "https://clob.polymarket.com"
H = os.path.dirname(os.path.abspath(__file__))
LEDGER = os.path.join(H, "live", "paper_trades.csv")
SUMMARY = os.path.join(H, "live", "paper_summary.md")
FIELDS = ["opened", "market_id", "event", "question", "category", "fee_type", "side", "outcome", "price", "shares", "fee",
          "cost", "qty_at_price", "spread", "hours_left", "volume24h", "status", "result", "pnl", "settled"]
STAKE, MAX_GAP = 10.0, 0.05
# No NEW bets from Jan 1, 2027 (midnight ET; Will, Dec 29 2026). Open bets still settle and old results stay.
NO_NEW_BETS_FROM = dt.datetime(2027, 1, 1, 5, tzinfo=dt.timezone.utc)
CRYPTO = re.compile(r"\b(up or down|bitcoin|btc|ethereum|eth|solana|sol|xrp|dogecoin|doge|crypto)\b", re.I)
S = requests.Session(); S.headers["User-Agent"] = "polymarket-research/0.1 (paper study)"


def get(base, path, params=None, tries=5):
    for i in range(tries):
        try:
            r = S.get(base + path, params=params, timeout=40)
            if r.status_code == 429 or r.status_code >= 500: time.sleep(2 + 2 * i); continue
            if r.status_code >= 400: return None
            return r.json()
        except Exception as e:
            print("retry", e); time.sleep(1 + i)
    return None


def f(x):
    try: return float(x)
    except (TypeError, ValueError): return None


def jl(x):
    try: return json.loads(x) if isinstance(x, str) else (x or [])
    except Exception: return []


def category(m):
    ft = (m.get("feeType") or "").lower()
    if ft: return ft.replace("_fees", "").replace("_", " ")
    return "no fee"


def fee(shares, p, m):
    sch = m.get("feeSchedule") or {}
    if not m.get("feesEnabled") or not sch: return 0.0
    rate = f(sch.get("rate")) or 0.0
    return round(shares * rate * min(p, 1 - p) ** (f(sch.get("exponent")) or 1), 4)


def ledger():
    return list(csv.DictReader(open(LEDGER))) if os.path.exists(LEDGER) else []


def settle(led, now):
    n = 0
    for t in led:
        if t["status"] != "open": continue
        m = get(G, f"/markets/{t['market_id']}"); time.sleep(0.05)
        if not m or not m.get("closed"): continue
        prices = [f(x) for x in jl(m.get("outcomePrices"))]
        outs = jl(m.get("outcomes"))
        if len(prices) != 2 or None in prices or max(prices) < 0.99: continue  # not cleanly resolved yet
        winner = outs[prices.index(max(prices))] if outs else ""
        won = winner == t["outcome"]
        sh, p, fe = float(t["shares"]), float(t["price"]), float(t["fee"])
        t.update(status="settled", result=winner, settled=now.isoformat(timespec="seconds"),
                 pnl=round(sh * ((1 - p) if won else -p) - fe, 2)); n += 1
    return n


def open_new(led, now):
    have = {t["market_id"] for t in led}; new = []
    lo, hi = (now + dt.timedelta(hours=1)).isoformat(), (now + dt.timedelta(hours=24)).isoformat()
    markets = []
    for off in range(0, 5000, 500):
        res = get(G, "/markets", {"closed": "false", "active": "true", "end_date_min": lo, "end_date_max": hi, "limit": 500, "offset": off})
        if not res: break
        markets += res
        if len(res) < 500: break
        time.sleep(0.2)
    for m in markets:
        mid = str(m.get("id"))
        if mid in have or not m.get("enableOrderBook") or not m.get("acceptingOrders", True): continue
        outs, toks = jl(m.get("outcomes")), jl(m.get("clobTokenIds"))
        if len(outs) != 2 or len(toks) != 2: continue
        q = m.get("question") or ""
        if CRYPTO.search(q) or "crypto" in (m.get("feeType") or ""): continue
        bb, ba = f(m.get("bestBid")), f(m.get("bestAsk"))
        if bb is None or ba is None or ba <= 0 or ba - bb > MAX_GAP: continue
        try: hrs = (dt.datetime.fromisoformat(m["endDate"].replace("Z", "+00:00")) - now).total_seconds() / 3600
        except Exception: continue
        if not 1 <= hrs <= 24: continue
        for i, price in ((0, ba), (1, round(1 - bb, 4))):
            if not 0.70 <= price <= 0.98: continue
            book = get(CLOB, "/book", {"token_id": toks[i]}); time.sleep(0.05)
            asks = sorted(((f(a.get("price")), f(a.get("size"))) for a in (book or {}).get("asks", [])), key=lambda x: x[0])
            if not asks: break
            best, qty = asks[0]
            if best is None or abs(best - price) > 0.011 or not 0.70 <= best <= 0.98: break
            sh = max(math.floor(STAKE / best), 1)
            if qty < sh: break
            fe = fee(sh, best, m)
            ev = (m.get("events") or [{}])[0]
            new.append(dict(opened=now.isoformat(timespec="seconds"), market_id=mid, event=(ev.get("title") or "")[:80], question=q[:120],
                            category=category(m), fee_type=m.get("feeType") or "", side=("YES" if i == 0 else "NO") if outs[0].lower() == "yes" else str(i),
                            outcome=outs[i], price=best, shares=sh, fee=fe, cost=round(sh * best + fe, 2), qty_at_price=qty,
                            spread=round(ba - bb, 4), hours_left=round(hrs, 1), volume24h=round(f(m.get("volume24hr")) or 0),
                            status="open", result="", pnl="", settled=""))
            have.add(mid); break
    return new


def summary(led, now):
    done = [t for t in led if t["status"] == "settled"]
    L = ["# Polymarket favorite rule: PAPER results", "",
         f"Updated {now.isoformat(timespec='minutes')}. Same rule as the Kalshi favorite trader: $10 per trade, live prices, estimated taker fee. Crypto price markets skipped.", ""]
    if done:
        pnl = sum(float(t["pnl"]) for t in done); cost = sum(float(t["cost"]) for t in done)
        won = sum(float(t["pnl"]) > 0 for t in done); avgp = sum(float(t["price"]) for t in done) / len(done)
        L.append(f"- Settled: {len(done)} trades, won {won} ({won / len(done):.1%} vs {avgp:.1%} implied by price), P&L ${pnl:,.2f} ({pnl / cost * 100:+.1f}%)")
        by = {}
        for t in done: by.setdefault(t["category"], []).append(t)
        for c, xs in sorted(by.items(), key=lambda kv: -len(kv[1])):
            L.append(f"  - {c}: {len(xs)} trades, won {sum(float(t['pnl']) > 0 for t in xs)}, P&L ${sum(float(t['pnl']) for t in xs):,.2f}")
    else:
        L.append("- No settled trades yet.")
    op = [t for t in led if t["status"] == "open"]
    L.append(f"- Open: {len(op)} (${sum(float(t['cost']) for t in op):,.2f} at risk)")
    open(SUMMARY, "w").write("\n".join(L) + "\n")


def main():
    now = dt.datetime.now(dt.timezone.utc)
    led = ledger(); n_set = settle(led, now); new = open_new(led, now) if now < NO_NEW_BETS_FROM else []; led += new
    os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
    with open(LEDGER, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS); w.writeheader(); w.writerows(led)
    summary(led, now)
    print(f"polymarket paper: settled {n_set}, opened {len(new)}")


if __name__ == "__main__":
    main()
