"""Is kacdata.com's Kalshi order-book record good enough to pay for? Compares it with Kalshi's own minute prices and trades.
Uses at most MOST free downloads. Prints and saves match rates only: never the key, never their raw data (this repo is public, and their terms bar sharing it).
Good enough, set before looking: 90%+ of the files we ask for exist, 95%+ of minutes match Kalshi exactly (to a tenth of a cent) on both sides, 99%+ of Kalshi's trades are there,
and the rebuilt book is crossed (buyers above sellers) in under 1% of minutes.   Usage: KACDATA_KEY=... python lab/kacdata_check.py"""
import datetime as dt, io, os, random, sys, time
import pandas as pd, pyarrow as pa, pyarrow.compute as pc, pyarrow.parquet as pq, requests
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import trader_data as T

BASE = "https://api.kacdata.com/v1/kalshi"; MOST = 80; EACH = 3; utc = dt.timezone.utc; used = 0; bytes_in = 0
KINDS = {"KXBTC15M": "Bitcoin 15-min", "KXETH15M": "Ethereum 15-min", "KXSOL15M": "Solana 15-min", "KXHIGHNY": "NYC high temp", "KXHIGHCHI": "Chicago high temp", "KXNCAAMBGAME": "College basketball",
         "KXNFLGAME": "NFL games", "KXNBAGAME": "NBA games", "KXBTCD": "Bitcoin daily", "KXAAAGASW": "Gas weekly", "KXCS2GAME": "Counter-Strike"}
day0 = lambda d: dt.datetime.combine(d, dt.time(0), utc).timestamp()


def get(path, key=None):
    """(status, bytes). The key goes only to kacdata itself: a redirect elsewhere is followed without it."""
    global used, bytes_in
    for k in range(3):
        try:
            r = requests.get(f"{BASE}/{path}", headers={"api_key": key} if key else {}, timeout=180, allow_redirects=False)
            if r.status_code in (301, 302, 303, 307, 308): r = requests.get(r.headers["location"], timeout=300)
        except requests.RequestException as e: print("  retry:", type(e).__name__); time.sleep(5); continue
        if r.status_code < 500: break
        time.sleep(5)
    else: return 0, b""
    if key and r.status_code == 200: used += 1; bytes_in += len(r.content)
    return r.status_code, r.content


def secs(col):
    """A timestamp column as seconds since 1970 (None stays None)."""
    return [None if x is None else x / 1e6 for x in pc.cast(pc.cast(col, pa.timestamp("us", tz=getattr(col.type, "tz", None))), pa.int64()).to_pylist()]


def rebuild(tab, marks):
    """Replays the book in file order. {minute end: (best yes bid, best yes ask)}, plus how many of Kalshi's own full snapshots came mid-day and the longest silence."""
    c = {n: tab.column(n) for n in tab.column_names}; ts, loc, ev, side = secs(c["timestamp"]), secs(c["local_timestamp"]), c["event_type"].to_pylist(), c["delta_side"].to_pylist()
    price, size = (pc.cast(c[n], pa.float64()).to_pylist() for n in ("delta_price", "delta_size")); L = {n: c[n] for n in ("yes_prices", "yes_sizes", "no_prices", "no_sizes")}
    book = {"yes": {}, "no": {}}; out, i, now, snaps, gap, last = {}, 0, 0, 0, 0, None; marks = sorted(marks)
    def top(): y, n = (max(book[s]) if book[s] else 0 for s in ("yes", "no")); return y / 1e4, 1 - n / 1e4
    for k in range(len(ev)):
        t = ts[k] if ts[k] is not None else loc[k]; now = max(now, t)
        while i < len(marks) and marks[i] < now: out[marks[i]] = top() if k else None; i += 1
        if ev[k] == "orderbook_snapshot":
            v = {n: L[n][k].as_py() or [] for n in L}
            for s in ("yes", "no"): book[s] = {round(float(p) * 1e4): float(q) for p, q in zip(v[s + "_prices"], v[s + "_sizes"])}
            snaps += 0 < k < len(ev) - 1
        else:
            b, p = book[side[k]], round(price[k] * 1e4); q = b.get(p, 0) + size[k]
            if q > 1e-9: b[p] = q
            else: b.pop(p, None)
        if last is not None and 0 < k < len(ev) - 1: gap = max(gap, loc[k] - last)
        last = loc[k] if k else None
    while i < len(marks): out[marks[i]] = None; i += 1      # after their last message: not judged
    return {m: v for m, v in out.items() if v}, snaps, gap


def all_trades(ticker, a, z):
    """Every trade Kalshi lists for this market between a and z: {id: contracts}, or None if there are too many to page through."""
    for path in ("/markets/trades", "/historical/trades")[::-1 if z < T.OLD else 1]:
        out, cur = {}, None
        for _ in range(40):
            r = T.api(path, {"ticker": ticker, "min_ts": int(a), "max_ts": int(z), "limit": 1000, **({"cursor": cur} if cur else {})}); x = (r or {}).get("trades") or []
            out.update({q["trade_id"]: float(q["count_fp"]) for q in x if a + 10 <= T.stamp(q["created_time"]) < z - 10}); cur = (r or {}).get("cursor")
            if not cur or not x: break
        else: return None
        if out: return out
    return {}


def pick(cat):
    """Random markets per kind from their catalog, with real trading by Kalshi's own record. Nothing is downloaded from kacdata to choose."""
    newest = dt.datetime.now(utc).date() - dt.timedelta(days=23); r = random.Random(20261230); out = []
    for s, label in KINDS.items():
        c = cat[(cat.series == s) & (cat.end < day0(newest)) & (cat.end > day0(dt.date(2026, 9, 10)))]; rows = c.to_dict("records"); r.shuffle(rows); n = 0
        for q in rows[:60]:
            m = dict(ticker=q["market_ticker"], close_time=dt.datetime.fromtimestamp(q["end"], utc).isoformat()); C = T.candles(m, q["end"] - 3 * 86400, q["end"], 1); by = {}
            for x in C: by.setdefault(dt.datetime.fromtimestamp(x[0] - 1, utc).date(), []).append(x)
            by = {d: v for d, v in by.items() if d >= dt.date(2026, 9, 9)}
            if not by: continue
            d = max(by, key=lambda d: sum(x[3] for x in by[d]))
            if sum(x[3] for x in by[d]) < 500: continue
            out.append((label, q["market_ticker"], d, [x for x in by[d] if x[0] < min(q["end"], day0(d) + 86400)])); n += 1
            if n == EACH: break
        print(f"{label}: {len(c):,} markets in their catalog we could use, {n} picked", flush=True)
    r.shuffle(out); return out


def main():
    key = (os.environ.get("KACDATA_KEY") or "").strip()
    if not key: sys.exit("No key: the secret KACDATA_KEY is empty or has another name.")
    st, b = get("markets.parquet")
    if st != 200: sys.exit(f"Their market catalog didn't load (status {st}).")
    cat = pd.read_parquet(io.BytesIO(b)); cat["end"] = [min(x) for x in zip(*((pd.to_datetime(cat[c], utc=True) - pd.Timestamp(0, tz="UTC")).dt.total_seconds().fillna(9e9) for c in ("record_end", "market_end")))]
    print(f"Catalog: {len(cat):,} markets, {cat.series.nunique():,} series"); picks = pick(cat); R = []; asked = 0
    for label, tk, d, C in picks:
        if used + 2 > MOST: break
        p = f"{d:%Y/%m/%d}/{tk}.parquet"; asked += 1; st, b = get("l2/" + p, key)
        if st in (401, 429): sys.exit(f"Stopped: kacdata answered {st} ({'key not accepted' if st == 401 else 'download allowance used up'}).")
        if st != 200: print(f"{label}: no order-book file (status {st})", flush=True); R.append(dict(label=label, file=0)); continue
        size = len(b); tab = pq.read_table(io.BytesIO(b)); got, snaps, gap = rebuild(tab, [c[0] for c in C]); pairs = [(got[c[0]], c) for c in C if c[0] in got]
        off = [max(abs(g[0] - c[1]), abs(g[1] - c[2])) for g, c in pairs]; x = dict(label=label, file=1, mb=size / 1e6, rows=tab.num_rows, minutes=len(C), judged=len(pairs), exact=sum(o < 0.0011 for o in off), near=sum(o < 0.0101 for o in off),
            crossed=sum(g[0] >= g[1] for g, _ in pairs), snaps=snaps, gap=gap, k_trades=0, both=0)
        st, b = get("trades/" + p, key); mine = all_trades(tk, day0(d), day0(d) + 86400)
        if mine and st in (200, 404): ids = set(pq.read_table(io.BytesIO(b)).column("trade_id").to_pylist()) if st == 200 else set(); x.update(k_trades=len(mine), both=len(ids & set(mine)))
        R.append(x); print(f"{label}: {x['judged']}/{x['minutes']} minutes judged, {x['near'] / max(x['judged'], 1):.1%} within 1c, trades {x['both']}/{x['k_trades']}", flush=True)
    r = pd.DataFrame(R); f = r[r.file == 1] if len(r) else r
    if not len(f): sys.exit("No order-book files came back, so there is nothing to compare.")
    s = f.sum(numeric_only=True); files, near, exact, crossed, cover = len(f) / asked, s.near / max(s.judged, 1), s.exact / max(s.judged, 1), s.crossed / max(s.judged, 1), s.judged / max(s.minutes, 1); tr = s.both / max(s.k_trades, 1)
    ok = files >= .90 and exact >= .95 and tr >= .99 and crossed < .01 and s.k_trades > 0
    L = ["# Kacdata check: is their record good enough to pay for?", "", f"**{'GOOD ENOUGH' if ok else 'NOT GOOD ENOUGH'}** by the marks set before looking.", "", "| | Result | Needed |", "|---|---|---|",
         f"| Files that exist | {len(f)} of {asked} ({files:.0%}) | 90% |", f"| Minutes matching Kalshi exactly, both sides | {exact:.1%} of {s.judged:,.0f} | 95% |", f"| Kalshi's trades they have | {tr:.2%} of {s.k_trades:,.0f} | 99% |", f"| Minutes with a crossed book | {crossed:.2%} | under 1% |", "",
         f"Within 1c: {near:.1%}. Minutes we could judge: {cover:.0%} of Kalshi's. Downloads used: {used}. Average file {s.mb / len(f):.2f} MB, {s.rows / len(f):,.0f} messages.", "", "| Kind | Files | Minutes judged | Exact | Trades found | Longest silence | MB each |", "|---|---|---|---|---|---|---|"]
    for k, g in r.groupby("label"):
        h = g[g.file == 1]; z = h.sum(numeric_only=True)
        L.append(f"| {k} | {len(h)}/{len(g)} | " + (f"{z.judged:,.0f} | {z.exact / max(z.judged, 1):.1%} | {z.both / max(z.k_trades, 1):.1%} | {h.gap.max() / 60:.0f} min | {h.mb.mean():.2f} |" if len(h) else "-- | -- | -- | -- | -- |"))
    os.makedirs(os.path.join(H, "out"), exist_ok=True); open(os.path.join(H, "out", "kacdata.md"), "w").write("\n".join(L) + "\n"); print("\n" + "\n".join(L))


if __name__ == "__main__": main()
