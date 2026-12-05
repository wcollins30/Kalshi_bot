"""Order executor with safeguards (DEMO ONLY for now; real-money mode is disabled in code).

Turns a paper-trader signal (ticker, side, price) into a Kalshi order, behind these guards, checked in order:
  1. Kill switch: a file live/KILL in the repo, or env KALSHI_KILL=1, stops every order.
  2. Mode: "paper" (default, never calls the API) or "demo" (Kalshi's practice exchange). "live" raises.
  3. Sanity: side must be yes/no, price 70-98c, count >= 1.
  4. Limits (live/limits.json): max $ per bet, max $ open at once, max orders per day, daily loss stop.
  5. No double orders: a stable client_order_id per (ticker, side, day); a repeat signal is skipped, and a
     retry after a network error can't buy twice because Kalshi rejects a reused client_order_id.
  6. Never pays more than the signal: limit order at the signal price, immediate-or-cancel, so it fills at
     that price or better, or not at all (a partial fill is fine).
Every attempt (sent, filled, skipped and why) goes to live/orders.csv, with the paper price beside the fill
price so live-vs-paper slippage can be measured.

Keys come only from environment variables (GitHub secrets), never from files in the repo:
  KALSHI_KEY_ID, KALSHI_PRIVATE_KEY (PEM text). Base URL for demo: https://demo-api.kalshi.co/trade-api/v2
"""
import base64, csv, datetime as dt, hashlib, json, os, time, uuid
H = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(H, "orders.csv")
LIMITS = os.path.join(H, "limits.json")
KILL_FILE = os.path.join(H, "KILL")
BASES = {"demo": "https://demo-api.kalshi.co/trade-api/v2"}
FIELDS = ["time", "mode", "ticker", "side", "signal_price", "count", "client_order_id", "status", "reason",
          "filled", "avg_price", "cost", "slip_cents", "order_id"]


class Blocked(Exception):
    pass


def limits():
    d = {"max_bet_usd": 15, "max_open_usd": 150, "max_orders_per_day": 60, "daily_loss_stop_usd": 40}
    if os.path.exists(LIMITS): d.update(json.load(open(LIMITS)))
    return d


def mode():
    m = os.environ.get("KALSHI_MODE", "paper").strip().lower()
    if m == "live":
        raise Blocked("real-money mode is disabled in code until the go-live step")
    if m not in ("paper", "demo"):
        raise Blocked(f"unknown mode {m!r}")
    return m


def killed():
    return os.path.exists(KILL_FILE) or os.environ.get("KALSHI_KILL", "") == "1"


def client_order_id(ticker, side, day):
    return "pb-" + hashlib.sha1(f"{ticker}|{side}|{day}".encode()).hexdigest()[:24]


def log_rows():
    return list(csv.DictReader(open(LOG))) if os.path.exists(LOG) else []


def write_log(row):
    new = not os.path.exists(LOG)
    with open(LOG, "a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, extrasaction="ignore")
        if new: w.writeheader()
        w.writerow(row)


class Client:
    """Minimal signed Kalshi client: signs timestamp + method + path with the account key (Ed25519 or RSA-PSS)."""
    def __init__(self, m, key_id=None, pem=None, session=None):
        import requests
        from cryptography.hazmat.primitives import serialization
        self.base = BASES[m]; self.key_id = key_id or os.environ["KALSHI_KEY_ID"]
        self.key = serialization.load_pem_private_key((pem or os.environ["KALSHI_PRIVATE_KEY"]).encode(), password=None)
        self.s = session or requests.Session()

    def _headers(self, method, path):
        from cryptography.hazmat.primitives import hashes
        from cryptography.hazmat.primitives.asymmetric import padding
        ts = str(int(time.time() * 1000))
        from cryptography.hazmat.primitives.asymmetric import ed25519
        msg = (ts + method + "/trade-api/v2" + path).encode()
        if isinstance(self.key, ed25519.Ed25519PrivateKey):  # newer Kalshi keys are Ed25519
            sig = self.key.sign(msg)
        else:  # RSA keys: RSA-PSS with SHA-256
            sig = self.key.sign(msg, padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.DIGEST_LENGTH), hashes.SHA256())
        return {"KALSHI-ACCESS-KEY": self.key_id, "KALSHI-ACCESS-SIGNATURE": base64.b64encode(sig).decode(),
                "KALSHI-ACCESS-TIMESTAMP": ts, "Content-Type": "application/json"}

    def get(self, path, params=None):
        r = self.s.get(self.base + path, params=params, headers=self._headers("GET", path), timeout=30)
        r.raise_for_status(); return r.json()

    def post(self, path, body):
        r = self.s.post(self.base + path, data=json.dumps(body), headers=self._headers("POST", path), timeout=30)
        if r.status_code >= 400: raise RuntimeError(f"{r.status_code} {r.text[:300]}")
        return r.json()

    def open_exposure_usd(self):
        pos = self.get("/portfolio/positions", {"limit": 1000, "count_filter": "position"})
        return sum(abs(float(p.get("market_exposure", 0))) / 100 for p in pos.get("market_positions", []))

    def order(self, ticker, side, count, price_cents, coid):
        """V2 order endpoint. Buying YES = bid at the YES price; buying NO = ask (sell YES) at 1 - NO price.
        Returns {order_id, filled, avg_price (in the side's own terms), fee_per_contract}."""
        yes_px = price_cents / 100 if side == "yes" else 1 - price_cents / 100
        body = {"ticker": ticker, "side": "bid" if side == "yes" else "ask", "count": f"{count}.00",
                "price": f"{yes_px:.4f}", "time_in_force": "immediate_or_cancel",
                "self_trade_prevention_type": "taker_at_cross", "client_order_id": coid}
        o = self.post("/portfolio/events/orders", body) or {}
        filled = float(o.get("fill_count") or 0)
        avg_yes = float(o.get("average_fill_price") or 0)
        avg = (avg_yes if side == "yes" else 1 - avg_yes) if filled else 0.0
        return {"order_id": o.get("order_id", ""), "filled": filled, "avg_price": avg,
                "fee_per_contract": float(o.get("average_fee_paid") or 0)}


def today_stats(rows, day):
    sent = [r for r in rows if r["time"][:10] == day and r["status"] in ("filled", "partial", "no_fill", "sent")]
    loss = -sum(float(r.get("realized") or 0) for r in rows if r["time"][:10] == day and float(r.get("realized") or 0) < 0)
    return len(sent), loss


def place(ticker, side, price, budget_usd=10.0, now=None, client=None, realized_loss_today=0.0, open_usd=None):
    """Try one order for a paper signal. Returns the log row. Never raises for a blocked order; it logs it."""
    now = now or dt.datetime.now(dt.timezone.utc); day = now.date().isoformat()
    row = dict(time=now.isoformat(timespec="seconds"), ticker=ticker, side=str(side).lower(), signal_price=price,
               client_order_id=client_order_id(ticker, str(side).lower(), day), filled=0, cost=0)
    try:
        if killed(): raise Blocked("kill switch on")
        row["mode"] = m = mode()
        side = row["side"]
        if side not in ("yes", "no"): raise Blocked(f"bad side {side!r}")
        p = float(price)
        if not 0.70 <= p <= 0.98: raise Blocked(f"price {p} outside 70-98c")
        lim = limits()
        count = int(min(budget_usd, lim["max_bet_usd"]) // p)
        if count < 1: raise Blocked("budget below one contract")
        row["count"] = count
        rows = log_rows()
        if any(r["client_order_id"] == row["client_order_id"] and r["status"] in ("filled", "partial", "no_fill", "sent") for r in rows):
            raise Blocked("already ordered this market today")
        n_today, _ = today_stats(rows, day)
        if n_today >= lim["max_orders_per_day"]: raise Blocked("max orders per day reached")
        if realized_loss_today >= lim["daily_loss_stop_usd"]: raise Blocked(f"daily loss stop (${realized_loss_today:.2f})")
        if m == "paper":
            row.update(status="paper", reason="paper mode: no API call", filled=count, avg_price=p, cost=round(count * p, 2), slip_cents=0)
            write_log(row); return row
        client = client or Client(m)
        exposure = open_usd if open_usd is not None else client.open_exposure_usd()
        if exposure + count * p > lim["max_open_usd"]: raise Blocked(f"max open ${lim['max_open_usd']} (now ${exposure:.2f})")
        o = client.order(ticker, side, count, int(round(p * 100)), row["client_order_id"])
        filled, avg = o["filled"], o["avg_price"]
        cost = filled * (avg + o.get("fee_per_contract", 0))
        row.update(status="filled" if filled >= count else "partial" if filled else "no_fill", reason="", filled=filled,
                   avg_price=round(avg, 4), cost=round(cost, 2), slip_cents=round((avg - p) * 100, 2) if filled else "",
                   order_id=o.get("order_id", ""))
    except Blocked as b:
        row.update(status="blocked", reason=str(b))
    except Exception as e:  # network/API error: logged as 'error'; the same client_order_id protects a retry
        row.update(status="error", reason=str(e)[:200])
    write_log(row); return row


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description="Demo smoke test: one small order on Kalshi's practice exchange.")
    ap.add_argument("ticker"); ap.add_argument("side"); ap.add_argument("price", type=float)
    a = ap.parse_args()
    print(place(a.ticker, a.side, a.price))
