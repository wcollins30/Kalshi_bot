# 15-minute BTC model bot: PAPER results

Last good check 2026-12-31T21:34 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 182 | 81 (45%) | 55% | $-335.00 (-18.1%) |
| missed | 67 | 36 (54%) | 57% | $9.53 (+1.4%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1253 checks (lower is better): model 0.1194, Kalshi's price 0.1137.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 1205 checks: learner 0.1211, formula 0.1215, Kalshi's price 0.1162.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
