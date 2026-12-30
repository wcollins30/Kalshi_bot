"""Is either exchange's free public feed running behind? Reads the same market's book several times a second and compares it with real-time coin prices."""
import json, time, urllib.request, collections, statistics as st, datetime as dt
from concurrent.futures import ThreadPoolExecutor
pool = ThreadPoolExecutor(8); G = "https://gateway.polymarket.us/v1"; K = "https://external-api.kalshi.com/trade-api/v2"
def get(u, extra=None):
    t = time.time(); r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "kalshi-paper-bot/gap", "Accept": "application/json", **(extra or {})}), timeout=8); b = json.loads(r.read()); return b, dict(r.headers), t, time.time()
stamp = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
while time.time() % 900 > 420 or time.time() % 900 < 40: time.sleep(5)
w = int(time.time()) // 900 * 900; slug = f"cpc-btc-updown-15m-{dt.datetime.fromtimestamp(w, dt.timezone.utc):%Y-%m-%d-%H%Mz}"; km = get(f"{K}/markets?series_ticker=KXBTC15M&status=open")[0]["markets"][0]["ticker"]; print(slug, km)
b, h, *_ = get(f"{G}/markets/{slug}/book"); print("Polymarket book headers:", {k: v for k, v in h.items() if k.lower() in ("age", "cache-control", "cf-cache-status", "date", "x-cache", "via", "expires", "last-modified", "etag")}); print({k: (v if not isinstance(v, (list, dict)) else "...") for k, v in b["marketData"].items()})
b, h, *_ = get(f"{K}/markets/{km}/orderbook"); print("Kalshi book headers:", {k: v for k, v in h.items() if k.lower() in ("age", "cache-control", "cf-cache-status", "date", "x-cache", "via", "expires")})
R = []; t0 = time.time()
def one(name, u, f, extra=None):
    try: b, h, a, z = get(u, extra); return name, z, f(b), h
    except Exception as ex: return name, time.time(), None, {"err": type(ex).__name__ + str(getattr(ex, "code", ""))}
v = lambda o: float(o["px"]["value"])
def pb(b): d = b["marketData"]; return (max(map(v, d["bids"]), default=0), min(map(v, d["offers"]), default=1), stamp(d["transactTime"]) if d.get("transactTime") else None)
def kb(b): o = b.get("orderbook_fp") or b["orderbook"]; y, n = ([float(x[0]) for x in o.get(s + "_dollars") or []] for s in ("yes", "no")); return max(y, default=0), 1 - max(n, default=0)
def kl(b): m = b["markets"][0]; return float(m["yes_bid_dollars"]), float(m["yes_ask_dollars"])
def pl(b): m = b["markets"][0]; q = lambda k: float((m.get(k) or {}).get("value") or 0); return q("bestBidQuote"), q("bestAskQuote")
cb = lambda b: (float(b["price"]),)
while time.time() - t0 < 300:
    a = time.time(); n = int(a * 1000)
    js = [pool.submit(one, "poly book", f"{G}/markets/{slug}/book", pb), pool.submit(one, "poly book, cache dodged", f"{G}/markets/{slug}/book?x={n}", pb, {"Cache-Control": "no-cache"}), pool.submit(one, "poly listing", f"{G}/markets?slug={slug}", pl), pool.submit(one, "kalshi book", f"{K}/markets/{km}/orderbook?depth=5", kb), pool.submit(one, "kalshi listing", f"{K}/markets?tickers={km}", kl), pool.submit(one, "coinbase", "https://api.exchange.coinbase.com/products/BTC-USD/ticker", cb)]
    R += [j.result() for j in js]; time.sleep(max(0, 1 - (time.time() - a)))
by = collections.defaultdict(list); [by[r[0]].append(r) for r in R]
for n, x in by.items():
    ok = [r for r in x if r[2]]; print(f"\n{n}: {len(ok)} of {len(x)} answered; errors", collections.Counter(r[3].get("err") for r in x if not r[2])); hd = collections.Counter((r[3].get("CF-Cache-Status") or r[3].get("cf-cache-status") or r[3].get("X-Cache")) for r in ok); print("  cache:", dict(hd), "ages:", collections.Counter(r[3].get("Age") or r[3].get("age") for r in ok).most_common(6))
    run, last = [], None
    for r in ok:
        if last is None or r[2][:2] != last[0]: (run.append(r[1] - last[1]) if last else None); last = (r[2][:2], r[1])
    if run: print(f"  price changed {len(run)} times; seconds between changes: median {st.median(run):.1f}, longest {max(run):.0f}")
    lag = [r[1] - r[2][2] for r in ok if len(r[2]) > 2 and r[2][2]]
    if lag: lag.sort(); print(f"  the feed's own time stamp is behind by: median {st.median(lag):.1f}s, slowest tenth {lag[-len(lag) // 10]:.1f}s, fastest {lag[0]:.1f}s")
mid = lambda n: [(r[1], sum(r[2][:2]) / len(r[2][:2])) for r in by[n] if r[2]]
def at(s, t): x = [p for u, p in s if u <= t]; return x[-1] if x else None
def lead(a, b):
    """Which shift (seconds) makes b's moves line up best with a's? Positive: b is that much later."""
    out = []
    for s in range(-15, 61):
        X = [(at(a, t), at(a, t - 3), at(b, t + s), at(b, t + s - 3)) for t in [t0 + 5 + i for i in range(230)]]; X = [(p - q, r - u) for p, q, r, u in X if None not in (p, q, r, u)]
        if len(X) < 60: continue
        mx, my = st.mean(x for x, _ in X), st.mean(y for _, y in X); sx = sum((x - mx) ** 2 for x, _ in X) ** .5; sy = sum((y - my) ** 2 for _, y in X) ** .5
        if sx and sy: out.append((round(sum((x - mx) * (y - my) for x, y in X) / sx / sy, 2), s))
    return sorted(out, reverse=True)[:4]
print()
for a, b in (("kalshi book", "poly book"), ("kalshi book", "poly book, cache dodged"), ("kalshi book", "poly listing"), ("kalshi book", "kalshi listing"), ("coinbase", "kalshi book"), ("coinbase", "poly book")): print(f"{b} compared with {a}: best match (strength, seconds later)", lead(mid(a), mid(b)))
print("\nside by side, every 5 seconds: kalshi book | poly book | poly time stamp age"); K1, P1 = [r for r in by["kalshi book"] if r[2]], [r for r in by["poly book"] if r[2]]
for a, b in list(zip(K1, P1))[::5]: print(f"{a[1] - t0:5.0f}s  {a[2][0]:.3f}/{a[2][1]:.3f}  {b[2][0]:.3f}/{b[2][1]:.3f}  {b[1] - b[2][2] if b[2][2] else -1:.1f}s")
