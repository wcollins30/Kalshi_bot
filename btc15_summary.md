# 15-minute BTC model bot: PAPER results

Last good check 2026-12-30T13:03 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 68 | 34 (50%) | 56% | $-45.16 (-6.5%) |
| missed | 23 | 11 (48%) | 62% | $-31.51 (-13.7%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 461 checks (lower is better): model 0.1269, Kalshi's price 0.1193.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 435 checks: learner 0.1298, formula 0.1300, Kalshi's price 0.1223.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
