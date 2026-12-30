"""NEAR 15-minute PAPER bot: is the profit from the past-price tests really there to be had?

PAPER ONLY, like btc15_bot.py, which does nearly all the work here: no Kalshi key, no code that can place an order.

Why: on Dec 29, 2026 the learner's bets on NEAR made money on two separate stretches of past prices (1,018 bets +6.9%, then 640 bets
+16.3%), paying 1 cent more than the saved ask. Reasons to doubt it: NEAR was picked from six coins, the learner's odds were less
accurate than Kalshi's price, and a price saved once a minute may never have been on offer. Only live prices can settle that.

What differs from the other coin bots, to match those tests:
  - The LEARNER's odds make the bets, not the formula's. (The formula is still scored beside it.)
  - It looks only at 12, 10, 8, 5, 3, 2 and 1 minutes left. First time per window with 5+ points of edge after fees, gap 5c or less,
    price 5-95c, $10. As before, a bet counts only if that price or better is still there about a second later; the rest are "missed".
  - NEAR has minutes with no Coinbase trade. The last price is carried forward up to 5 minutes, for studying and for live odds.
  - It asks Kalshi for new markets and results a few seconds after the other bots, which all ask at once.
Rule, set before the first bet: judge once, at 1,000 settled bets. Keep only with a profit after fees and t >= 2 by day.
Otherwise drop it. No tuning before that."""
import copy, sys, time
import learner

GAP_MINUTES = 5


def fill(minutes, upto=None):
    """Carry the last value forward over gaps of up to GAP_MINUTES. Longer gaps stay gaps."""
    out = dict(minutes); ts = sorted(minutes)
    for a, b in zip(ts, ts[1:] + [ts[-1] if upto is None else int(upto // 60) * 60]):
        v = minutes[a]; v = v if isinstance(v, float) else (v[1], v[1])                # (open, close) while studying
        if b - a <= (GAP_MINUTES + 1) * 60:
            for t in range(a + 60, b, 60): out[t] = v
    return out


def study(*args):
    plain = learner.windows; learner.windows = lambda have: plain(fill(have)); learner.main(*args)


if __name__ == "__main__" and len(sys.argv) == 4: study(*sys.argv[1:]); sys.exit()

import btc15_bot as B

LOOK_AT = (720, 600, 480, 300, 180, 120, 60); EDGE, GAP = 0.05, 0.05
B.STUDY = __file__
B.RULE = "Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that."
B.LEARNER_TITLE = "## The learner (it makes the bets on this coin)"
B.LEARNER_RULE = "These accuracy numbers are information only. The bets are what is judged."


def pick(p, book):
    """(side, price, chance, edge, qty) with the bigger edge if it clears the bar, else None."""
    yb, ybq, ya, yaq = book; out = []
    if ya - yb > GAP + B.EPS: return None
    for side, price, q, win in (("YES", ya, yaq, p), ("NO", round(1 - yb, 4), ybq, 1 - p)):
        if not B.LO - B.EPS <= price <= B.HI + B.EPS: continue
        c = B.contracts_for(price); edge = win - price - B.taker_fee(c, price) / c
        if edge >= EDGE and q >= c: out.append((side, price, win, edge, q))
    return max(out, key=lambda x: x[3]) if out else None


class Learner(B.Learner):
    def think(self, secs_left, idx, strike, prices, now):
        if not self.minutes: return {}
        view = copy.copy(self); view.minutes = fill(self.minutes, now)
        out = B.Learner.think(view, secs_left, idx, strike, prices, now); self.last_err = view.last_err; return out


class Bot(B.Bot):
    def __init__(self): super().__init__(); self.learner = Learner()

    def end_window(self): super().end_window(); self.next_find = time.time() + 6; self.next_settle = time.time() + 14

    def choose(self, p, seen, book, left, before):
        if p is None or book is None or before is None or seen.get("learner") is None: return None      # p is None when the exchanges disagree
        if not any(before > m >= left and before - left < 10 for m in LOOK_AT): return None
        return pick(seen["learner"], book)


if __name__ == "__main__":
    import os, threading
    bot = Bot()
    if os.environ.get("BOT_BACKUP") == "1": threading.Thread(target=B.backup_forever, daemon=True).start()
    threading.Thread(target=bot.learner.forever, daemon=True).start()
    bot.run()
