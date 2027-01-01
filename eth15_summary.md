# 15-minute ETH model bot: PAPER results

Last good check 2027-01-01T04:34 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 201 | 85 (42%) | 47% | $-3.75 (-0.2%) |
| missed | 62 | 32 (52%) | 50% | $89.17 (+14.1%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1355 checks (lower is better): model 0.1309, Kalshi's price 0.1274.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 1317 checks: learner 0.1320, formula 0.1312, Kalshi's price 0.1288.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
