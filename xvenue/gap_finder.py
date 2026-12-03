"""Kalshi vs Polymarket: find the same question on both venues and log price gaps (paper only, public APIs).
Matching is fuzzy (shared words + numbers + close dates), so the output is a ranked candidate list that needs a
human/Claude check before any gap counts. Writes xvenue/out/pairs_latest.csv, appends xvenue/out/gaps_log.csv."""
import csv, datetime as dt, json, os, re, sys, time
import requests
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "backtest"))
import weather_backtest as wb
G = "https://gamma-api.polymarket.com"; S = requests.Session(); S.headers["User-Agent"] = "xvenue-research/0.1"
STOP = set("will the be a an of in on at by to for and or is are than more less above below before after this that with from as its it what who which how many any yes no win wins winner 2025 2026 2027".split())
now = dt.datetime.now(dt.timezone.utc)

def toks(s):
    s = (s or "").lower().replace("$", " ").replace(",", "")
    words = [w for w in re.findall(r"[a-z][a-z\.\-']+|\d+(?:\.\d+)?", s) if (w[0].isdigit() and w not in ("2025", "2026", "2027")) or (w not in STOP and len(w) > 1)]
    return set(words)

def poly_markets():
    out, seen = [], set()
    for off in range(0, 20000, 100):
        try:
            r = S.get(G + "/events", params={"closed": "false", "active": "true", "limit": 100, "offset": off, "order": "volume24hr", "ascending": "false"}, timeout=40).json()
        except Exception as e:
            print("poly err", off, e); time.sleep(3); continue
        if isinstance(r, dict):
            r = r.get("data") or r.get("events") or []
        if not isinstance(r, list):
            print("poly unexpected response:", str(r)[:200]); break
        if not r: break
        for e in r:
            if not isinstance(e, dict): continue
            for m in e.get("markets") or []:
                if m.get("closed") or m.get("slug") in seen: continue
                bb, ba = m.get("bestBid"), m.get("bestAsk")
                if bb is None or ba is None: continue
                liq = float(m.get("liquidity") or 0)
                if liq < 500: continue
                seen.add(m.get("slug"))
                out.append(dict(q=(m.get("question") or "") + " " + (m.get("groupItemTitle") or ""), end=m.get("endDate") or e.get("endDate"),
                                bid=float(bb), ask=float(ba), liq=liq, slug=m.get("slug")))
        if len(r) < 100: break
        time.sleep(0.15)
    return out

def kalshi_markets(n_series):
    seen = {}
    for r in csv.DictReader(open(os.path.join(H, "..", "scanner", "out", "series_all.csv"))): seen.setdefault(r["series"], r)
    ser = [r["series"] for r in sorted(seen.values(), key=lambda r: -float(r["volume"] or 0)) if r.get("frequency") != "fifteen_min"][:n_series]
    out = []
    for s in ser:
        cursor = None
        for _ in range(5):
            p = {"series_ticker": s, "status": "open", "limit": 1000}
            if cursor: p["cursor"] = cursor
            res = wb.kalshi("/markets", p)
            if not res or "__error__" in res: break
            for m in res.get("markets", []):
                b, a = wb.to_dollars(wb.pick(m, "yes_bid_dollars", "yes_bid")), wb.to_dollars(wb.pick(m, "yes_ask_dollars", "yes_ask"))
                if not b or not a or a >= 1: continue
                q = (m.get("title") or "") + " " + (m.get("yes_sub_title") or m.get("subtitle") or "")
                out.append(dict(q=q.strip(), end=m.get("close_time"), bid=b, ask=a, ticker=m["ticker"], series=s))
            cursor = res.get("cursor")
            if not cursor: break
        time.sleep(0.03)
    return out

def days(x):
    try: return dt.datetime.fromisoformat(x.replace("Z", "+00:00"))
    except Exception: return None

def main():
    try:
        P = poly_markets()
    except Exception as e:
        print("polymarket fetch crashed:", e); P = []
    K = kalshi_markets(400)
    print(f"polymarket {len(P)} markets, kalshi {len(K)} markets", flush=True)
    idx = {}
    for i, p in enumerate(P):
        p["t"] = toks(p["q"]); p["d"] = days(p["end"])
        for w in p["t"]: idx.setdefault(w, []).append(i)
    pairs = []
    for k in K:
        kt = toks(k["q"]); kd = days(k["end"])
        if len(kt) < 2: continue
        cand = {}
        for w in kt:
            if len(idx.get(w, [])) > 400: continue  # too common to be informative
            for i in idx.get(w, []): cand[i] = cand.get(i, 0) + 1
        for i, c in cand.items():
            p = P[i]
            j = c / len(kt | p["t"])
            if j < 0.6: continue
            nk = {w for w in kt if w[0].isdigit()}; np_ = {w for w in p["t"] if w[0].isdigit()}
            if nk != np_: continue  # numbers (strikes, years, dates) must agree
            if kd and p["d"] and abs((kd - p["d"]).total_seconds()) > 3 * 86400: continue
            # buy YES on the cheaper venue, NO on the other
            c1 = k["ask"] + (1 - p["bid"]); c2 = p["ask"] + (1 - k["bid"])
            fee = wb.taker_fee(100, min(k["ask"], 1 - k["bid"]), 0.07) / 100
            best = min(c1, c2) + fee
            if abs((k["bid"] + k["ask"]) / 2 - (p["bid"] + p["ask"]) / 2) > 0.15: continue  # a huge gap is almost always a mismatched question
            pairs.append(dict(time=now.isoformat(timespec="minutes"), match=round(j, 2), kalshi=k["q"][:110], k_ticker=k["ticker"],
                              k_bid=k["bid"], k_ask=k["ask"], poly=p["q"][:110], poly_slug=p["slug"], p_bid=p["bid"], p_ask=p["ask"],
                              mid_gap=round((k["bid"] + k["ask"]) / 2 - (p["bid"] + p["ask"]) / 2, 3), locked_cost=round(best, 3),
                              locked_edge=round(1 - best, 3), poly_liq=round(p["liq"])))
    pairs.sort(key=lambda x: (-x["locked_edge"], -x["match"]))
    os.makedirs(os.path.join(H, "out"), exist_ok=True)
    with open(os.path.join(H, "out", "last_run.txt"), "w") as fh:
        fh.write(f"{now.isoformat(timespec='minutes')} polymarket={len(P)} kalshi={len(K)} pairs={len(pairs)} locked_edge>0={sum(x['locked_edge'] > 0 for x in pairs)}\n")
        fh.write("sample kalshi: " + " || ".join(k["q"][:80] for k in K[:5]) + "\n")
        fh.write("sample polymarket: " + " || ".join(p["q"][:80] for p in P[:5]) + "\n")
    if pairs:
        with open(os.path.join(H, "out", "pairs_latest.csv"), "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(pairs[0])); w.writeheader(); w.writerows(pairs[:1500])
        lg = os.path.join(H, "out", "gaps_log.csv"); new = not os.path.exists(lg)
        with open(lg, "a", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(pairs[0]))
            if new: w.writeheader()
            w.writerows([x for x in pairs if x["locked_edge"] > 0])
    print(f"pairs: {len(pairs)}, with locked edge > 0 after one fee: {sum(x['locked_edge'] > 0 for x in pairs)}")
    for x in pairs[:15]: print(f"  edge {x['locked_edge']:+.3f} match {x['match']} | K {x['kalshi'][:60]} {x['k_bid']}/{x['k_ask']} | P {x['poly'][:60]} {x['p_bid']}/{x['p_ask']}")

if __name__ == "__main__":
    main()
