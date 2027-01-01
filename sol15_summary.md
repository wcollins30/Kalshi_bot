# 15-minute SOL model bot: PAPER results

Last good check 2027-01-01T23:34 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 269 | 112 (42%) | 52% | $-423.67 (-15.4%) |
| missed | 89 | 41 (46%) | 53% | $-104.87 (-11.6%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1859 checks (lower is better): model 0.1244, Kalshi's price 0.1215.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 1807 checks: learner 0.1252, formula 0.1253, Kalshi's price 0.1237.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
