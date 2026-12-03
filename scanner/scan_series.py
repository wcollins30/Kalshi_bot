"""Stage A: map Kalshi. For every series: settled markets in the last N days, volume, frequency, category.
Writes scanner/out/series_<shard>.csv. Paper only, public data."""
import argparse, csv, datetime as dt, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backtest"))
import weather_backtest as wb

def all_series():
    out, cursor = [], None
    for _ in range(60):
        params = {"limit": 1000}
        if cursor: params["cursor"] = cursor
        res = wb.kalshi("/series", params)
        if not res or "__error__" in res: break
        out += res.get("series") or []
        cursor = res.get("cursor")
        if not cursor: break
    return out

def main(shard, nshards, days):
    ser = sorted(all_series(), key=lambda s: s.get("ticker", ""))
    mine = [s for i, s in enumerate(ser) if i % nshards == shard]
    print(f"{len(ser)} series; shard {shard}: {len(mine)}", flush=True)
    since = int((dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)).timestamp())
    rows, t0 = [], time.time()
    for i, s in enumerate(mine):
        res = wb.kalshi("/markets", {"series_ticker": s["ticker"], "status": "settled", "min_close_ts": since, "limit": 1000})
        ms = (res or {}).get("markets", []) if res and "__error__" not in res else []
        ms = [m for m in ms if m.get("result") in ("yes", "no")]
        vol = sum(float(wb.pick(m, "volume_fp", "volume") or 0) for m in ms)
        ev = {m.get("event_ticker") for m in ms}
        rows.append(dict(series=s["ticker"], title=(s.get("title") or "")[:80], category=s.get("category"),
                         frequency=s.get("frequency"), fee=s.get("fee_type"), settled=len(ms), events=len(ev),
                         volume=round(vol), source=str([x.get("name") for x in (s.get("settlement_sources") or [])])[:80]))
        time.sleep(0.02)
        if i % 500 == 0: print(f"  {i}/{len(mine)} {(time.time()-t0)/60:.0f} min", flush=True)
    os.makedirs(os.path.join(os.path.dirname(__file__), "out"), exist_ok=True)
    with open(os.path.join(os.path.dirname(__file__), "out", f"series_{shard}.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", type=int, default=0); ap.add_argument("--nshards", type=int, default=1)
    ap.add_argument("--days", type=int, default=90)
    a = ap.parse_args(); main(a.shard, a.nshards, a.days)
