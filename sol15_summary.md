# 15-minute SOL model bot: PAPER results

Last good check 2026-12-30T16:03 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 72 | 31 (43%) | 53% | $-153.40 (-20.9%) |
| missed | 25 | 12 (48%) | 53% | $-17.20 (-6.8%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 504 checks (lower is better): model 0.1133, Kalshi's price 0.1085.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 477 checks: learner 0.1139, formula 0.1129, Kalshi's price 0.1127.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
