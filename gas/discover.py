"""Find Kalshi gas-price series and describe their markets (paper only, public data)."""
import collections, datetime as dt, os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backtest"))
import weather_backtest as wb

out = ["# Kalshi gas-price market discovery", ""]
series = []
cursor = None
for _ in range(50):
    params = {"limit": 1000}
    if cursor:
        params["cursor"] = cursor
    res = wb.kalshi("/series", params)
    if not res or "__error__" in res:
        out.append(f"/series error: {res}")
        break
    series += res.get("series") or []
    cursor = res.get("cursor")
    if not cursor:
        break
out.append(f"Total series listed: {len(series)}")
gas = [s for s in series if any(w in (s.get("title", "") + " " + s.get("ticker", "")).lower() for w in ("gas price", "gasoline", "aaa", "gas "))]
out.append(f"Gas-like series: {len(gas)}")
for s in gas:
    out += ["", f"## {s.get('ticker')} — {s.get('title')}",
            f"- frequency {s.get('frequency')}, category {s.get('category')}, fee {s.get('fee_type')} x{s.get('fee_multiplier')}",
            f"- settlement sources: {json.dumps(s.get('settlement_sources'))[:300]}"]
    ms = wb.list_settled_markets(s["ticker"])
    ms = [m for m in ms if m.get("result") in ("yes", "no")]
    if not ms:
        out.append("- no settled markets")
        continue
    closes = sorted(m.get("close_time", "") for m in ms)
    ev = collections.Counter(m.get("event_ticker") for m in ms)
    vols = sorted((float(m.get("volume_fp") or m.get("volume") or 0) for m in ms), reverse=True)
    out += [f"- settled markets {len(ms)} in {len(ev)} events, {closes[0][:10]} to {closes[-1][:10]}",
            f"- markets per event (median) {sorted(ev.values())[len(ev)//2]}; volume per market median {vols[len(vols)//2]:.0f}, top {vols[0]:.0f}",
            f"- strike types {dict(collections.Counter(m.get('strike_type') for m in ms))}"]
    for m in sorted(ms, key=lambda m: m.get("close_time", ""))[-3:]:
        out.append("- example: " + json.dumps({k: m.get(k) for k in ("ticker", "event_ticker", "title", "subtitle", "strike_type",
            "floor_strike", "cap_strike", "expiration_value", "result", "open_time", "close_time", "volume")})[:500])
    # distinct settlement values per event = our free AAA history
    vals = {}
    for m in ms:
        if m.get("expiration_value"):
            vals[m["event_ticker"]] = (m.get("close_time", "")[:10], m["expiration_value"])
    out.append(f"- events with a settlement value: {len(vals)}; last few: {sorted(vals.values())[-5:]}")
os.makedirs(os.path.join(os.path.dirname(__file__), "results"), exist_ok=True)
open(os.path.join(os.path.dirname(__file__), "results", "discovery.md"), "w").write("\n".join(out + ["", "## Log", "```"] + wb.LOG + ["```"]) + "\n")
print("\n".join(out))
