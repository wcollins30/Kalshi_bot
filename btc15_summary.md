# 15-minute BTC model bot: PAPER results

Last good check 2027-01-01T16:04 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 256 | 118 (46%) | 56% | $-383.27 (-14.8%) |
| missed | 87 | 47 (54%) | 57% | $11.69 (+1.3%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1760 checks (lower is better): model 0.1250, Kalshi's price 0.1181.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 1692 checks: learner 0.1263, formula 0.1267, Kalshi's price 0.1211.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
