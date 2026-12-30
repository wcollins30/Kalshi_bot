# 15-minute SOL model bot: PAPER results

Last good check 2026-12-30T07:03 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 38 | 15 (39%) | 50% | $-115.03 (-29.7%) |
| missed | 12 | 5 (42%) | 50% | $-20.65 (-17.0%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 270 checks (lower is better): model 0.1157, Kalshi's price 0.1092.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 251 checks: learner 0.1201, formula 0.1167, Kalshi's price 0.1160.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
