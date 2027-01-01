# 15-minute SOL model bot: PAPER results

Last good check 2027-01-01T14:34 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 236 | 94 (40%) | 52% | $-482.53 (-20.1%) |
| missed | 78 | 35 (45%) | 53% | $-114.54 (-14.5%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1634 checks (lower is better): model 0.1226, Kalshi's price 0.1186.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 1588 checks: learner 0.1225, formula 0.1233, Kalshi's price 0.1206.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
