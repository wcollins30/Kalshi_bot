"""Collect every settled KXRAIN market with its bid/ask 24, 18, 12 and 6 hours before close (hourly candles).
Feeds backtest/rain_model.py. Usage: python backtest/rain_collect.py SHARD NSHARDS -> scanner/out/rain_quotes_SHARD.csv"""
import csv, datetime as dt, os, sys, time
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, "..")
sys.path.insert(0, H); sys.path.insert(0, os.path.join(ROOT, "gas")); sys.path.insert(0, os.path.join(ROOT, "scanner"))
import weather_backtest as wb
from collect import hourly_candles
from rain_forecast import parse_ticker

HOURS = (24, 18, 12, 6)


def main(shard, nshards):
    ms = [m for m in wb.list_settled_markets("KXRAIN") if m.get("result") in ("yes", "no")]
    ms = sorted(ms, key=lambda m: m["ticker"])
    mine = [m for i, m in enumerate(ms) if i % nshards == shard]
    print(f"{len(ms)} settled KXRAIN markets, shard {shard}: {len(mine)}", flush=True)
    rows, t0 = [], time.time()
    for i, m in enumerate(mine):
        p = parse_ticker(m["ticker"])
        if not p: continue
        try:
            c = int(dt.datetime.fromisoformat(m["close_time"].replace("Z", "+00:00")).timestamp())
            o = int(dt.datetime.fromisoformat(m["open_time"].replace("Z", "+00:00")).timestamp())
        except Exception:
            continue
        cs = hourly_candles("KXRAIN", m["ticker"], max(o, c - 30 * 3600), c + 3600) or []
        time.sleep(0.03)
        row = dict(ticker=m["ticker"], event=m.get("event_ticker"), city=p[0], day=p[1].isoformat(), close=c,
                   result=m["result"], volume=m.get("volume_fp") or m.get("volume") or "")
        for hrs in HOURS:
            ts = c - hrs * 3600
            q = [x for x in cs if x[0] and x[0] <= ts and ts - x[0] <= 7200 and x[1] is not None and x[2] is not None]
            if q: _, bid, ask, _, hv = q[-1]
            else: bid = ask = hv = ""
            row.update({f"bid{hrs}": bid, f"ask{hrs}": ask, f"vol{hrs}": hv})
        rows.append(row)
        if i % 250 == 0: print(f"  {i}/{len(mine)} {(time.time() - t0) / 60:.0f} min", flush=True)
    out = os.path.join(ROOT, "scanner", "out", f"rain_quotes_{shard}.csv")
    with open(out, "w", newline="") as fh:
        if rows:
            w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print("wrote", out, len(rows), flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
