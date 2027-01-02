# 15-minute ETH model bot: PAPER results

Last good check 2027-01-02T10:04 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 310 | 139 (45%) | 49% | $73.01 (+2.3%) |
| missed | 86 | 48 (56%) | 52% | $125.73 (+14.3%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 2109 checks (lower is better): model 0.1290, Kalshi's price 0.1254.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 2053 checks: learner 0.1302, formula 0.1292, Kalshi's price 0.1270.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
