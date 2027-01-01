# 15-minute BTC model bot: PAPER results

Last good check 2027-01-01T09:34 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 230 | 106 (46%) | 56% | $-346.87 (-14.9%) |
| missed | 80 | 42 (52%) | 57% | $-21.95 (-2.7%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1591 checks (lower is better): model 0.1262, Kalshi's price 0.1203.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 1525 checks: learner 0.1281, formula 0.1287, Kalshi's price 0.1235.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
