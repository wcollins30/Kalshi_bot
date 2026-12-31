# 15-minute BTC model bot: PAPER results

Last good check 2026-12-31T19:03 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 172 | 79 (46%) | 55% | $-262.19 (-15.0%) |
| missed | 66 | 36 (55%) | 57% | $19.93 (+3.0%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1185 checks (lower is better): model 0.1191, Kalshi's price 0.1139.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 1141 checks: learner 0.1205, formula 0.1212, Kalshi's price 0.1161.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
