# 15-minute BTC model bot: PAPER results

Last good check 2027-01-01T20:34 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 272 | 124 (46%) | 57% | $-433.38 (-15.7%) |
| missed | 93 | 50 (54%) | 58% | $-0.29 (-0.0%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1880 checks (lower is better): model 0.1248, Kalshi's price 0.1185.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 1809 checks: learner 0.1263, formula 0.1266, Kalshi's price 0.1214.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
