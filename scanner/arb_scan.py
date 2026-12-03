"""Hourly Kalshi arbitrage scan (paper only): prices that contradict each other, after taker fees.
1. Ladders ("above $X" markets in one event): a higher strike's YES bid above a lower strike's YES ask.
   Buy YES low + buy NO high costs ask_low + (1 - bid_high) < $1 and pays at least $1.
2. Mutually exclusive brackets: sum of YES asks < $1 (buy every YES) or sum of YES bids > $1 (buy every NO).
Uses top-of-book prices from the market listing; depth is not checked, so hits are leads, not proof.
Appends hits to scanner/arb/hits.csv and a run summary to scanner/arb/runs.csv."""
import csv, datetime as dt, os, sys, time
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "..", "backtest"))
import weather_backtest as wb

def px(m, k):
    return wb.to_dollars(wb.pick(m, f"{k}_dollars", k))

def fee(p): return wb.taker_fee(100, p, 0.07) / 100  # per contract, at a 100-contract order

def main(n_series):
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    seen = {}
    for r in csv.DictReader(open(os.path.join(H, "out", "series_all.csv"))): seen.setdefault(r["series"], r)
    ranked = sorted(seen.values(), key=lambda r: -float(r["volume"] or 0))
    series = [r["series"] for r in ranked if r.get("frequency") not in ("fifteen_min",)][:n_series]
    hits, n_events, n_mk = [], 0, 0
    for s in series:
        res = wb.kalshi("/events", {"series_ticker": s, "status": "open", "with_nested_markets": "true", "limit": 200})
        for e in (res or {}).get("events", []) if res and "__error__" not in res else []:
            ms = [m for m in e.get("markets") or [] if m.get("status") in ("active", "open", None)]
            if len(ms) < 2: continue
            n_events += 1; n_mk += len(ms)
            q = []
            for m in ms:
                b, a = px(m, "yes_bid"), px(m, "yes_ask")
                if b is None or a is None or a <= 0 or a >= 1: continue
                q.append((m, b, a))
            ladder = [x for x in q if x[0].get("strike_type") in ("greater", "greater_or_equal") and x[0].get("floor_strike") is not None]
            ladder.sort(key=lambda x: float(x[0]["floor_strike"]))
            if len({float(x[0]["floor_strike"]) for x in ladder}) < max(3, len(ladder)):
                ladder = []  # not one ladder: repeated strikes mean different questions (e.g. rain in different cities)
            for i in range(len(ladder)):
                for j in range(i + 1, len(ladder)):
                    lo, hi = ladder[i], ladder[j]
                    if float(hi[0]["floor_strike"]) <= float(lo[0]["floor_strike"]): continue
                    cost = lo[2] + (1 - hi[1]) + fee(lo[2]) + fee(1 - hi[1])
                    if cost < 0.995 and hi[1] > 0:
                        hits.append(dict(time=now, kind="ladder", series=s, event=e.get("event_ticker"), legs=f"YES {lo[0]['ticker']} @{lo[2]} + NO {hi[0]['ticker']} @{round(1 - hi[1], 2)}",
                                         cost=round(cost, 4), edge=round(1 - cost, 4)))
            if e.get("mutually_exclusive") and len(q) == len(ms) and len(q) >= 2:
                sa = sum(x[2] for x in q) + sum(fee(x[2]) for x in q)
                sb = sum(1 - x[1] for x in q) + sum(fee(1 - x[1]) for x in q)
                if sa < 0.995:
                    hits.append(dict(time=now, kind="buy all YES", series=s, event=e.get("event_ticker"), legs=f"{len(q)} brackets", cost=round(sa, 4), edge=round(1 - sa, 4)))
                if sb < len(q) - 1 - 0.005:
                    hits.append(dict(time=now, kind="buy all NO", series=s, event=e.get("event_ticker"), legs=f"{len(q)} brackets", cost=round(sb, 4), edge=round(len(q) - 1 - sb, 4)))
        time.sleep(0.05)
    d = os.path.join(H, "arb"); os.makedirs(d, exist_ok=True)
    p = os.path.join(d, "hits.csv"); new = not os.path.exists(p)
    with open(p, "a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["time", "kind", "series", "event", "legs", "cost", "edge"])
        if new: w.writeheader()
        w.writerows(hits)
    p2 = os.path.join(d, "runs.csv"); new2 = not os.path.exists(p2)
    with open(p2, "a", newline="") as fh:
        w = csv.writer(fh)
        if new2: w.writerow(["time", "series", "events", "markets", "hits", "best_edge"])
        w.writerow([now, len(series), n_events, n_mk, len(hits), max([h["edge"] for h in hits], default="")])
    print(f"{now}: {len(series)} series, {n_events} events, {n_mk} markets, {len(hits)} hits")
    for h in sorted(hits, key=lambda h: -h["edge"])[:10]: print("  ", h)

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 300)
