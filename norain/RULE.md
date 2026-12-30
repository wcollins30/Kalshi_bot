# No-rain bot: how it will be judged

Set Dec 30, 2026 with Will's OK, when 6 bets had settled (all won). Paper only.

- Counted: every settled bet by this bot (norain_trades.csv on branch norain-data), at the flat $10 size (`flat10_pnl`), after fees, in the order they settle. A day's bets settle together, so each check uses the first full day that reaches the number.
- **At 300 settled bets:** stop the bot if it is losing money. Otherwise carry on. Being ahead here proves nothing.
- **At 500 settled bets:** the one verdict. It passes only with a profit and t of 2 or better, counted by day. Anything else is dropped.
- No changes to what it buys before then. A bug fix that doesn't change the bets is fine; write it down here.

Why these numbers: 627 past bets on this rule (Jul 15 to Dec 28) were replayed thousands of times. With their 3% edge, a bot passes at 500 about 73% of the time; with no edge, about 3%. "In profit at 300" alone would pass a bot with no edge half the time. December alone ran at only +0.8%, so a pass is not expected if that is the new normal.
