# 15-minute ETH model bot: PAPER results

Last good check 2026-12-31T00:03 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 100 | 40 (40%) | 47% | $-4.40 (-0.4%) |
| missed | 33 | 19 (58%) | 49% | $95.88 (+28.4%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 694 checks (lower is better): model 0.1428, Kalshi's price 0.1393.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 673 checks: learner 0.1459, formula 0.1434, Kalshi's price 0.1418.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
