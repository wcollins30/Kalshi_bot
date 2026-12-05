"""Demo connection check: signs in to Kalshi's DEMO exchange with the repo secrets and reads the exchange status,
balance and positions. Places NO orders. Writes live/demo_check.md."""
import datetime as dt, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import executor as ex

now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
L = ["# Kalshi DEMO connection check", "", f"Run {now}. Read-only: no orders placed.", ""]
try:
    if not os.environ.get("KALSHI_KEY_ID") or not os.environ.get("KALSHI_PRIVATE_KEY"):
        raise RuntimeError("secrets KALSHI_DEMO_KEY_ID / KALSHI_DEMO_PRIVATE_KEY not available to the workflow")
    c = ex.Client("demo")
    st = c.get("/exchange/status")
    L.append(f"- Exchange status: trading active = {st.get('trading_active')}, exchange active = {st.get('exchange_active')}")
    bal = c.get("/portfolio/balance")
    L.append(f"- Signed in OK. Demo balance: ${float(bal.get('balance', 0)) / 100:,.2f}")
    pos = c.get("/portfolio/positions", {"limit": 100})
    L.append(f"- Open demo positions: {len(pos.get('market_positions', []))}")
    L.append(f"- Open exposure seen by the executor: ${c.open_exposure_usd():,.2f}")
    L.append("\nRESULT: OK")
except Exception as e:
    msg = str(e).replace(os.environ.get("KALSHI_KEY_ID", "") or "\0", "<key id>")
    L.append(f"- Failed: {msg[:300]}")
    L.append("\nRESULT: FAILED")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "demo_check.md"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
