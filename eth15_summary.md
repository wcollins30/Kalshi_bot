# 15-minute ETH model bot: PAPER results

Last good check 2027-01-02T00:34 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 274 | 123 (45%) | 49% | $34.82 (+1.2%) |
| missed | 76 | 44 (58%) | 52% | $156.96 (+20.3%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1861 checks (lower is better): model 0.1260, Kalshi's price 0.1224.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 1811 checks: learner 0.1271, formula 0.1263, Kalshi's price 0.1240.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
