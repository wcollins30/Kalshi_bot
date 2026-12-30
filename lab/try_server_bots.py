"""Tries the two new server bots on live prices for a few minutes, away from the server. Nothing is traded or kept."""
import os, sys, time, collections; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "norain"))
os.environ["BOT_DATA"] = "/tmp/try"
import rainfast_bot as R
obs = R.reports(); got = {o[0] for o in obs}; print("reports:", len(obs), "from", len(got), "of", len(R.STATION), "stations; silent:", sorted(set(R.STATION.values()) - got)); print("with an hourly rain total:", [(o[0], o[3], round((o[2] - o[1]) / 60, 1)) for o in obs if o[3] is not None][:12])
late = sorted((o[2] - o[1]) / 60 for o in obs); print("minutes from time stamp to published: fastest tenth", round(late[len(late) // 10], 1), "usual", round(late[len(late) // 2], 1), "slowest tenth", round(late[-len(late) // 10], 1))
tk = [m["ticker"] for m in R.N.rain_markets()]; print("rain markets open:", len(tk), "not understood:", [t for t in tk if not R.day_start(t)]); os.makedirs("/tmp/try", exist_ok=True); rows = []; R.look(rows, tk, obs)
import gap_bot as B
C, G, games = B.main(int(sys.argv[1]))
print("\n== coin groups"); [print(k[0], B.iso(k[1]), collections.Counter(x[0] for x in v), sorted((lv, x[0]) for x, lv in v.items() if "15M" in x[1] or "updown" in x[1])[:6]) for k, v in C.items()]
print("== games matched", len(G), "of Polymarket's", {k: len(v) for k, v in games.items()}); hit = {i for v in G.values() for _, i in v}; print("examples:", [list(v) for v in list(G.values())[:4]]); print("not matched:", [(x[0], x[2], x[3]) for v in games.values() for x in v if x[0] not in hit][:40])
print(open("/tmp/try/gap_summary.md").read()); [print({k: r[k] for k in ("kind", "leg1", "leg2", "price1", "price2", "best_edge", "usd_at_first", "usd_after_2s", "profit_after_2s", "lasted_s", "minutes_left", "status")}) for r in B.S["rows"][:40]]
