# 15-minute SOL model bot: PAPER results

Last good check 2027-01-01T06:04 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 205 | 77 (38%) | 51% | $-516.81 (-24.7%) |
| missed | 67 | 30 (45%) | 53% | $-83.11 (-12.2%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1419 checks (lower is better): model 0.1250, Kalshi's price 0.1213.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 1374 checks: learner 0.1253, formula 0.1260, Kalshi's price 0.1236.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
