# 15-minute BTC model bot: PAPER results

Last good check 2027-01-01T18:04 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 263 | 119 (45%) | 56% | $-440.74 (-16.5%) |
| missed | 88 | 47 (53%) | 58% | $1.84 (+0.2%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1813 checks (lower is better): model 0.1247, Kalshi's price 0.1181.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 1743 checks: learner 0.1262, formula 0.1265, Kalshi's price 0.1211.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
