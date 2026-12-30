# 15-minute SOL model bot: PAPER results

Last good check 2026-12-30T19:33 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 84 | 34 (40%) | 52% | $-226.63 (-26.5%) |
| missed | 33 | 14 (42%) | 51% | $-57.48 (-17.1%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 592 checks (lower is better): model 0.1113, Kalshi's price 0.1069.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 564 checks: learner 0.1107, formula 0.1111, Kalshi's price 0.1106.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
