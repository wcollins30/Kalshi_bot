# 15-minute Bitcoin model bot: PAPER results

Last good check 2026-12-29T22:53 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 15 | 9 (60%) | 62% | $2.06 (+1.4%) |
| missed | 4 | 2 (50%) | 64% | $-9.55 (-23.6%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 105 checks (lower is better): model 0.1359, Kalshi's price 0.1343.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 96 checks: learner 0.1463, formula 0.1428, Kalshi's price 0.1420.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
