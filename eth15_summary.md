# 15-minute ETH model bot: PAPER results

Last good check 2026-12-30T03:14 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 26 | 8 (31%) | 51% | $-102.83 (-38.5%) |
| missed | 7 | 3 (43%) | 50% | $-17.17 (-24.1%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 170 checks (lower is better): model 0.1436, Kalshi's price 0.1336.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 160 checks: learner 0.1522, formula 0.1462, Kalshi's price 0.1392.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
