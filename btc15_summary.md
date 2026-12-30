# 15-minute BTC model bot: PAPER results

Last good check 2026-12-30T10:03 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 56 | 28 (50%) | 54% | $-34.46 (-6.0%) |
| missed | 19 | 9 (47%) | 60% | $-32.97 (-17.3%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 382 checks (lower is better): model 0.1188, Kalshi's price 0.1099.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 358 checks: learner 0.1219, formula 0.1213, Kalshi's price 0.1122.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
