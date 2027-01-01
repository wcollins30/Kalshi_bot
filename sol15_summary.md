# 15-minute SOL model bot: PAPER results

Last good check 2027-01-01T00:04 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 182 | 68 (37%) | 51% | $-496.46 (-26.7%) |
| missed | 61 | 28 (46%) | 53% | $-69.30 (-11.2%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1261 checks (lower is better): model 0.1205, Kalshi's price 0.1169.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 1220 checks: learner 0.1202, formula 0.1211, Kalshi's price 0.1190.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
