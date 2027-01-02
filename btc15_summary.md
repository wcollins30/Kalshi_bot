# 15-minute BTC model bot: PAPER results

Last good check 2027-01-02T06:34 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 311 | 141 (45%) | 56% | $-455.41 (-14.4%) |
| missed | 102 | 55 (54%) | 57% | $24.94 (+2.4%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 2141 checks (lower is better): model 0.1273, Kalshi's price 0.1216.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 2063 checks: learner 0.1294, formula 0.1293, Kalshi's price 0.1247.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
