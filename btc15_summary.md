# 15-minute BTC model bot: PAPER results

Last good check 2026-12-30T13:33 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 70 | 36 (51%) | 57% | $-32.74 (-4.6%) |
| missed | 24 | 12 (50%) | 63% | $-28.06 (-11.7%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 475 checks (lower is better): model 0.1242, Kalshi's price 0.1170.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 449 checks: learner 0.1269, formula 0.1270, Kalshi's price 0.1197.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
