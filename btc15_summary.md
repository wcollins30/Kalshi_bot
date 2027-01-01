# 15-minute BTC model bot: PAPER results

Last good check 2027-01-01T13:34 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 246 | 113 (46%) | 56% | $-384.85 (-15.4%) |
| missed | 85 | 46 (54%) | 57% | $13.15 (+1.5%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1696 checks (lower is better): model 0.1253, Kalshi's price 0.1184.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 1629 checks: learner 0.1268, formula 0.1272, Kalshi's price 0.1213.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
