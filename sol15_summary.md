# 15-minute SOL model bot: PAPER results

Last good check 2026-12-30T12:33 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 58 | 23 (40%) | 52% | $-157.83 (-26.7%) |
| missed | 17 | 7 (41%) | 51% | $-33.70 (-19.5%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 410 checks (lower is better): model 0.1129, Kalshi's price 0.1074.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 386 checks: learner 0.1152, formula 0.1136, Kalshi's price 0.1128.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
