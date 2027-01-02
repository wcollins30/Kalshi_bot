# 15-minute BTC model bot: PAPER results

Last good check 2027-01-02T09:34 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 323 | 147 (46%) | 56% | $-482.45 (-14.7%) |
| missed | 104 | 57 (55%) | 57% | $38.09 (+3.6%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 2222 checks (lower is better): model 0.1269, Kalshi's price 0.1214.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 2141 checks: learner 0.1291, formula 0.1289, Kalshi's price 0.1246.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
