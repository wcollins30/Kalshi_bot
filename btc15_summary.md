# 15-minute BTC model bot: PAPER results

Last good check 2026-12-31T06:33 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 133 | 63 (47%) | 56% | $-160.42 (-11.9%) |
| missed | 52 | 27 (52%) | 58% | $-4.17 (-0.8%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 910 checks (lower is better): model 0.1222, Kalshi's price 0.1170.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 875 checks: learner 0.1253, formula 0.1248, Kalshi's price 0.1196.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
