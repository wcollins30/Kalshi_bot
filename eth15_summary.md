# 15-minute ETH model bot: PAPER results

Last good check 2026-12-31T11:33 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 136 | 55 (40%) | 46% | $-6.12 (-0.4%) |
| missed | 41 | 23 (56%) | 50% | $96.85 (+23.1%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 930 checks (lower is better): model 0.1327, Kalshi's price 0.1292.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 905 checks: learner 0.1343, formula 0.1327, Kalshi's price 0.1311.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
