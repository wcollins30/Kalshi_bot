""""No rain" PAPER bot for the server. Runs next to the GitHub Actions bot and never touches its files.

PAPER ONLY: this file reads public Kalshi prices. It has no API key and no code that can place an order.

Rule: KXRAIN markets, buy NO ("no rain") when its ask is 70-98c and the bid-ask gap is 1c or less, 1 to 24 hours
before the market closes, once per market, only if enough contracts sit at that price for the whole bet.
Stake: $20 under 90c, $10 at 90c and up. Every bet also records what a flat $10 stake would have made.

Checks every 45 seconds. Results: norain_trades.csv and norain_summary.md in the data folder, which is its own
small git folder on the branch "norain-data", so backups never collide with the main branch.
Only the Python standard library is used. Settings (environment): NORAIN_DATA, NORAIN_BACKUP=1, KALSHI_BASE."""
import csv, datetime as dt, json, math, os, socket, subprocess, sys, time, traceback
import urllib.error, urllib.parse, urllib.request

BASES = [b for b in os.environ.get("KALSHI_BASE", "").split(",") if b] or [  # same two addresses, same order, as the current bot
    "https://external-api.kalshi.com/trade-api/v2", "https://api.elections.kalshi.com/trade-api/v2"]
DATA = os.environ.get("NORAIN_DATA", "/home/bot/norain-data")
LEDGER = os.path.join(DATA, "norain_trades.csv")
SUMMARY = os.path.join(DATA, "norain_summary.md")
BRANCH = "norain-data"

LO, HI, MAX_GAP = 0.70, 0.98, 0.01
MIN_HOURS, MAX_HOURS = 1, 24
BIG_STAKE, SMALL_STAKE, BIG_BELOW = 20, 10, 0.90
FLAT_STAKE = 10
CHECK_SECONDS = 45
SETTLE_SECONDS = 300          # look for results every 5 minutes
BACKUP_SECONDS = 600          # after a new bet or result, back up at most every 10 minutes
HEARTBEAT_SECONDS = 3600      # with no news, still back up hourly so GitHub shows the bot is alive

FIELDS = ["opened", "event", "ticker", "title", "side", "price", "spread", "hours_left", "qty_at_price",
          "stake", "contracts", "fee", "cost", "flat10_contracts", "flat10_fee", "flat10_cost",
          "status", "result", "pnl", "flat10_pnl", "settled"]
EPS = 1e-9


def log(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------- Kalshi (public, read-only)

class ApiDown(Exception):
    pass


def get(path, params=None):
    """JSON from Kalshi; None if Kalshi says the item doesn't exist; ApiDown if it can't be reached after 4 tries."""
    last = None
    for i in range(4):
        url = BASES[i % len(BASES)] + path + ("?" + urllib.parse.urlencode(params) if params else "")
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "kalshi-paper-bot/norain", "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=10) as r:
                return json.load(r)
        except urllib.error.HTTPError as ex:
            if ex.code == 404: return None
            last = ex
        except (OSError, ValueError) as ex:
            last = ex
        time.sleep(1 + i)
    raise ApiDown(f"{path}: {last}")


def rain_markets():
    out, cursor = [], None
    for _ in range(10):
        p = {"series_ticker": "KXRAIN", "status": "open", "limit": 1000}
        if cursor: p["cursor"] = cursor
        res = get("/markets", p) or {}
        out += res.get("markets") or []
        cursor = res.get("cursor")
        if not cursor: break
    return out


def bids(book, side):
    """[(price in dollars, contracts)] best first. Same reading of the order book as gas/record_books.levels."""
    out = []
    for lv in book.get(f"{side}_dollars") or book.get(side) or []:
        try: p, q = float(lv[0]), float(lv[1])
        except (TypeError, ValueError, IndexError): continue
        out.append((p / 100 if p > 1 else p, q))
    return sorted(out, key=lambda x: -x[0])


# ---------------------------------------------------------------- the rule

def contracts_for(stake, price):
    return max(int(stake / price + EPS), 1)


def taker_fee(c, price):
    return math.ceil(0.07 * c * price * (1 - price) * 100 - EPS) / 100


def profit(c, price, fee, won):
    return round(c * ((1 - price) if won else -price) - fee, 2)


def decide(market, book, now):
    """The bet to record for this market right now, or None."""
    close = dt.datetime.fromisoformat(market["close_time"].replace("Z", "+00:00"))
    hours = (close - now).total_seconds() / 3600
    if not MIN_HOURS <= hours <= MAX_HOURS: return None
    yes, no = bids(book, "yes"), bids(book, "no")
    if not yes or not no: return None
    yes_bid, qty = yes[0]                      # buying NO at the ask means matching the best YES bid
    price = round(1 - yes_bid, 4)
    gap = round(price - no[0][0], 4)
    if gap > MAX_GAP + EPS or not LO - EPS <= price <= HI + EPS: return None
    stake = BIG_STAKE if price < BIG_BELOW - EPS else SMALL_STAKE
    c, c10 = contracts_for(stake, price), contracts_for(FLAT_STAKE, price)
    if qty < c: return None                    # a real bet this size could not have filled; look again next check
    fee, fee10 = taker_fee(c, price), taker_fee(c10, price)
    return dict(opened=now.isoformat(timespec="seconds"), event=market.get("event_ticker", ""), ticker=market["ticker"],
                title=(market.get("title") or "")[:100], side="NO", price=price, spread=gap, hours_left=round(hours, 2),
                qty_at_price=qty, stake=stake, contracts=c, fee=fee, cost=round(c * price + fee, 2),
                flat10_contracts=c10, flat10_fee=fee10, flat10_cost=round(c10 * price + fee10, 2),
                status="open", result="", pnl="", flat10_pnl="", settled="")


# ---------------------------------------------------------------- results file

def load():
    if not os.path.exists(LEDGER): return []
    with open(LEDGER, newline="") as fh:
        rd = csv.DictReader(fh); rows = list(rd)
        if rd.fieldnames != FIELDS or any(None in r or None in r.values() for r in rows):
            raise SystemExit(f"{LEDGER} looks damaged. Stopping instead of overwriting it.")
    return rows


def write_safely(path, text):
    """Write to a temporary file, then swap it in, so a crash can never leave a half-written file."""
    tmp = path + ".tmp"
    with open(tmp, "w", newline="") as fh:
        fh.write(text); fh.flush(); os.fsync(fh.fileno())
    os.replace(tmp, path)


def save(rows):
    import io
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
    write_safely(LEDGER, buf.getvalue())


def write_summary(rows, now):
    done = [r for r in rows if r["status"] == "settled"]; still = [r for r in rows if r["status"] == "open"]
    def line(label, xs):
        if not xs: return f"| {label} | 0 | | | |"
        pnl, cost = sum(float(r["pnl"]) for r in xs), sum(float(r["cost"]) for r in xs)
        p10, c10 = sum(float(r["flat10_pnl"]) for r in xs), sum(float(r["flat10_cost"]) for r in xs)
        return (f"| {label} | {len(xs)} | {sum(r['result'] == 'no' for r in xs)} | ${pnl:,.2f} ({pnl / cost * 100:+.1f}%) "
                f"| ${p10:,.2f} ({p10 / c10 * 100:+.1f}%) |")
    L = ["# \"No rain\" server bot: PAPER results", "",
         f"Last good check {now.isoformat(timespec='minutes')}. Fake money, live prices. 70-98c, 1c gap, $20 under 90c, $10 at 90c and up.", "",
         "| | Settled | Won | Profit | If every bet were $10 |", "|---|---|---|---|---|",
         line("All", done), line("Under 90c", [r for r in done if float(r["price"]) < BIG_BELOW - EPS]),
         line("90c and up", [r for r in done if float(r["price"]) >= BIG_BELOW - EPS]), "",
         f"Open: {len(still)} bets, ${sum(float(r['cost']) for r in still):,.2f} at risk."]
    write_safely(SUMMARY, "\n".join(L) + "\n")


# ---------------------------------------------------------------- one check

def settle(rows, now):
    n = 0
    for r in rows:
        if r["status"] != "open": continue
        m = (get(f"/markets/{r['ticker']}") or {}).get("market") or {}
        if m.get("result") not in ("yes", "no"): continue
        won, price = m["result"] == "no", float(r["price"])
        r.update(status="settled", result=m["result"], settled=now.isoformat(timespec="seconds"),
                 pnl=profit(int(r["contracts"]), price, float(r["fee"]), won),
                 flat10_pnl=profit(int(r["flat10_contracts"]), price, float(r["flat10_fee"]), won))
        save(rows); n += 1
        log(f"settled {r['ticker']} {'WON' if won else 'LOST'} ${r['pnl']} (flat $10: ${r['flat10_pnl']})")
    return n


def look_for_bets(rows):
    have = {r["ticker"] for r in rows}; n = looked = 0
    for m in rain_markets():
        if m["ticker"] in have: continue
        now = dt.datetime.now(dt.timezone.utc)
        hours = (dt.datetime.fromisoformat(m["close_time"].replace("Z", "+00:00")) - now).total_seconds() / 3600
        if not MIN_HOURS <= hours <= MAX_HOURS: continue
        ob = get(f"/markets/{m['ticker']}/orderbook", {"depth": 5}) or {}; time.sleep(0.05); looked += 1
        bet = decide(m, ob.get("orderbook") or ob.get("orderbook_fp") or {}, dt.datetime.now(dt.timezone.utc))
        if not bet: continue
        rows.append(bet); have.add(bet["ticker"]); save(rows); n += 1
        log(f"paper bet {bet['ticker']} no rain at {bet['price'] * 100:.0f}c, ${bet['stake']} stake, {bet['hours_left']}h left")
    return n, looked


# ---------------------------------------------------------------- backup and watchdog

def git(*args):
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
    return subprocess.run(["git", "-C", DATA, *args], capture_output=True, text=True, timeout=90, env=env)


def backup():
    """Commit the results and push them to the norain-data branch. Never forces, never touches main."""
    try:
        git("add", "--", "norain_trades.csv", "norain_summary.md")
        if git("diff", "--cached", "--quiet").returncode:
            r = git("commit", "-qm", "No-rain paper results [skip ci]")
            if r.returncode: log("backup: commit failed:", r.stderr.strip()[-300:]); return False
        r = git("push", "-q", "origin", f"HEAD:refs/heads/{BRANCH}")
        if r.returncode: log("backup: push failed, will retry:", r.stderr.strip()[-300:]); return False
        log("backed up to GitHub"); return True
    except (OSError, subprocess.SubprocessError) as ex:
        log("backup failed, will retry:", ex); return False


def still_alive():
    """Tell systemd the bot is working; if these stop for 10 minutes, systemd restarts it."""
    addr = os.environ.get("NOTIFY_SOCKET")
    if not addr: return
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as s:
            s.settimeout(2)            # never let this message itself freeze the bot
            s.connect("\0" + addr[1:] if addr[0] == "@" else addr); s.sendall(b"WATCHDOG=1")
    except OSError as ex: log("watchdog message failed:", ex)


def main():
    os.makedirs(DATA, exist_ok=True)
    rows = load(); save(rows)
    log(f"no-rain paper bot started: {len(rows)} bets on file, {sum(r['status'] == 'open' for r in rows)} open. PAPER ONLY.")
    do_backup = os.environ.get("NORAIN_BACKUP") == "1"
    next_settle = next_backup = 0.0; last_ok_log = last_backup = -math.inf; saved_state = None
    while True:
        start = time.monotonic(); now = dt.datetime.now(dt.timezone.utc)
        try:
            new, looked = look_for_bets(rows)
            if start >= next_settle:
                new += settle(rows, now); next_settle = start + SETTLE_SECONDS
            write_summary(rows, now)
            if new or start - last_ok_log >= 600:
                log(f"check ok: {looked} rain markets looked at, {sum(r['status'] == 'open' for r in rows)} bets open"); last_ok_log = start
        except ApiDown as ex: log("Kalshi unreachable, trying again next check:", ex)
        except Exception: log("check failed, trying again next check:\n" + traceback.format_exc())
        state = (len(rows), sum(r["status"] == "settled" for r in rows))
        if do_backup and start >= next_backup and (state != saved_state or start - last_backup >= HEARTBEAT_SECONDS):
            next_backup = start + BACKUP_SECONDS
            if backup(): last_backup = start; saved_state = state
        still_alive()
        time.sleep(max(5, CHECK_SECONDS - (time.monotonic() - start)))


if __name__ == "__main__":
    main()
