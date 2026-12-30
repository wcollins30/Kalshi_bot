"""Were DOGE and NEAR just luck? One check on windows the first test never used. Past prices only. No bets, no effect on the bots.

lab/round3.py (Dec 29, 2026) tried our learner on six quiet coins and failed as a group. DOGE (+5.5%, t 1.2) and NEAR (+6.9%, t 1.4) made
money. That run only loaded prices from Sep 11 on, so every saved window before that is new to this method.
Same learner, same bets (first moment with 5+ points of edge after fees, gap 5c or less, $10). Nothing is changed but the dates and coins.
Written before the run: PASS = DOGE and NEAR together make money after fees paying 1 cent more than the saved ask, with t >= 2 by day,
on 100+ bets, on these windows ALONE. A pass earns a live paper rule. Anything else: luck, or too small to use, and both coins are dropped.
The old and new windows are never added together for the verdict, because the old ones are why these two coins were picked.
Results: lab/out/second_look.md"""
import datetime as dt, os
import numpy as np
import clues as C, round3 as R

COINS = ("DOGE", "NEAR"); stamp = lambda *d: int(dt.datetime(*d, tzinfo=dt.timezone.utc).timestamp())
BEGIN, END = stamp(2026, 5, 1), stamp(2026, 9, 11, 3)          # quotes start Jun 26; the weeks before are for learning only


def main(data, out):
    got = {c: R.quiet(BEGIN, c, data) for c in COINS}
    assert all(r["open"].max() + 900 <= END for r, _ in got.values())
    span = lambda r: f"{dt.datetime.fromtimestamp(r['open'].min(), dt.timezone.utc):%b %d} to {dt.datetime.fromtimestamp(r['open'].max(), dt.timezone.utc):%b %d}"
    L = ["# DOGE and NEAR on windows the first test never used", "", f"Run {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC. Past prices only; the running bots were not touched.", "",
         "Windows: " + "; ".join(f"{c} {len(np.unique(r['open'])):,}, {span(r)}" for c, (r, _) in got.items()) + ".", ""]
    body = R.report(got, .05); L += [x for x in body if not x.startswith("**Verdict")]
    b = np.vstack([R.bets(r, p, .05, .01) for r, p in got.values()]); m, t = (b[:, 1].sum(), C.day_t(b[:, 0], b[:, 1])[1]) if len(b) > 5 else (0, 0)
    L += [f"**Verdict: {'PASS' if len(b) >= 100 and m > 0 and t >= 2 else 'NOT PASSED'}.** {len(b)} bets, {'-' if m < 0 else ''}${abs(m):,.0f} paying 1 cent more, t {t:+.1f}. Needed: 100+ bets and a profit with t of 2 or more."]
    os.makedirs(out, exist_ok=True); open(os.path.join(out, "second_look.md"), "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__": main({c: R.load(c, BEGIN, END) for c in ("BTC", *COINS)}, os.path.join(C.HERE, "out"))
