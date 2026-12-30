# 15-minute Bitcoin model bot: PAPER results

Last good check 2026-12-30T00:23 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 21 | 13 (62%) | 64% | $6.71 (+3.2%) |
| missed | 9 | 5 (56%) | 64% | $-7.33 (-8.1%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 149 checks (lower is better): model 0.1360, Kalshi's price 0.1296.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 137 checks: learner 0.1419, formula 0.1374, Kalshi's price 0.1316.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
