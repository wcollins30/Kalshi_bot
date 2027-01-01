# 15-minute SOL model bot: PAPER results

Last good check 2027-01-01T18:04 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 249 | 100 (40%) | 52% | $-472.99 (-18.6%) |
| missed | 81 | 36 (44%) | 53% | $-119.57 (-14.5%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1722 checks (lower is better): model 0.1228, Kalshi's price 0.1189.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 1673 checks: learner 0.1230, formula 0.1235, Kalshi's price 0.1210.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
