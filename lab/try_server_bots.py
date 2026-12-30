"""Tries the two new server bots on live prices for a few minutes, away from the server. Nothing is traded or kept."""
import os, sys, collections; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "norain")); os.environ["BOT_DATA"] = "/tmp/try"; os.makedirs("/tmp/try", exist_ok=True)
import rainfast_bot as R
ms = R.N.rain_markets(); print("RAIN RULES:", (ms[0].get("rules_primary") or "")[:500], "|", (ms[0].get("rules_secondary") or "")[:900]); print("stations named:", {m["ticker"].split("-")[-1]: (m.get("rules_primary") or "")[:150] for m in ms if m["ticker"].split("-")[-1] in ("NYC", "CHI", "CLT", "MCI", "SLC", "NAPA", "HOU", "DC")})
import gap_bot as B
C, G, games = B.main(int(sys.argv[1]))
print("\n== coin questions", collections.Counter(k[0].split()[0] for k in C), list(C)[:12]); print("== games matched", len(G), "of", {k: len(v) for k, v in games.items()})
print(open("/tmp/try/gap_summary.md").read()); print(B.S["days"]); [print(r) for r in B.S["rows"][:40]]
