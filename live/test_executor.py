"""Offline tests for live/executor.py safeguards (fake client, no network). Run: python live/test_executor.py"""
import datetime as dt, importlib, os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import executor as ex

class Fake:
    def __init__(self, fill="all", exposure=0.0): self.calls = []; self.fill = fill; self.exposure = exposure
    def open_exposure_usd(self): return self.exposure
    def order(self, ticker, side, count, price_cents, coid):
        self.calls.append((ticker, side, count, price_cents, coid))
        n = count if self.fill == "all" else count // 2 if self.fill == "half" else 0
        return {"order_id": "o1", "fill_count": n, "remaining_count": count - n, "taker_fill_cost": n * price_cents}

def fresh(tmp):
    ex.LOG = os.path.join(tmp, "orders.csv"); ex.LIMITS = os.path.join(tmp, "limits.json"); ex.KILL_FILE = os.path.join(tmp, "KILL")
    for v in ("KALSHI_MODE", "KALSHI_KILL"): os.environ.pop(v, None)
    for f in (ex.LOG, ex.KILL_FILE):
        if os.path.exists(f): os.remove(f)

NOW = dt.datetime(2026, 12, 5, 18, 0, tzinfo=dt.timezone.utc)
ok = 0
def check(name, cond):
    global ok
    assert cond, name; ok += 1; print("ok -", name)

with tempfile.TemporaryDirectory() as t:
    fresh(t)
    r = ex.place("KXRAIN-26DEC05-CHI", "NO", 0.80, now=NOW)
    check("paper mode makes no API call and logs a paper fill", r["status"] == "paper" and r["count"] == 12)

    fresh(t); os.environ["KALSHI_MODE"] = "live"
    check("live mode is refused", ex.place("T-1", "yes", 0.8, now=NOW)["status"] == "blocked")

    fresh(t); os.environ["KALSHI_MODE"] = "demo"; f = Fake()
    r = ex.place("T-2", "YES", 0.85, now=NOW, client=f)
    check("demo order sent as limit at the signal price", f.calls == [("T-2", "yes", 11, 85, r["client_order_id"])] and r["status"] == "filled")
    r2 = ex.place("T-2", "yes", 0.85, now=NOW, client=f)
    check("repeat signal same day does not order twice", r2["status"] == "blocked" and len(f.calls) == 1)

    fresh(t); os.environ["KALSHI_MODE"] = "demo"
    check("bad side blocked", ex.place("T-3", "maybe", 0.85, now=NOW, client=Fake())["status"] == "blocked")
    check("price outside 70-98c blocked", ex.place("T-4", "no", 0.60, now=NOW, client=Fake())["status"] == "blocked")

    fresh(t); os.environ["KALSHI_MODE"] = "demo"
    r = ex.place("T-5", "no", 0.75, budget_usd=100, now=NOW, client=Fake())
    check("bet capped at max_bet_usd ($15 -> 20 contracts at 75c)", r["count"] == 20)

    fresh(t); os.environ["KALSHI_MODE"] = "demo"
    check("max open exposure blocks", ex.place("T-6", "no", 0.9, now=NOW, client=Fake(exposure=145))["status"] == "blocked")
    check("daily loss stop blocks", ex.place("T-7", "no", 0.9, now=NOW, client=Fake(), realized_loss_today=41)["status"] == "blocked")

    fresh(t); os.environ["KALSHI_MODE"] = "demo"; open(ex.KILL_FILE, "w").close(); f = Fake()
    check("kill switch file stops orders", ex.place("T-8", "no", 0.9, now=NOW, client=f)["status"] == "blocked" and not f.calls)

    fresh(t); os.environ["KALSHI_MODE"] = "demo"; os.environ["KALSHI_KILL"] = "1"
    check("kill switch env stops orders", ex.place("T-9", "no", 0.9, now=NOW, client=Fake())["status"] == "blocked")

    fresh(t); os.environ["KALSHI_MODE"] = "demo"
    check("partial fill recorded", ex.place("T-10", "no", 0.9, now=NOW, client=Fake(fill="half"))["status"] == "partial")
    check("no fill recorded", ex.place("T-11", "no", 0.9, now=NOW, client=Fake(fill="none"))["status"] == "no_fill")

    class Boom(Fake):
        def order(self, *a): raise RuntimeError("timeout")
    fresh(t); os.environ["KALSHI_MODE"] = "demo"
    r = ex.place("T-12", "no", 0.9, now=NOW, client=Boom())
    check("API error logged, not raised", r["status"] == "error")

print(f"\n{ok} checks passed")
