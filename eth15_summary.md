# 15-minute ETH model bot: PAPER results

Last good check 2027-01-02T01:04 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 276 | 123 (45%) | 49% | $14.12 (+0.5%) |
| missed | 77 | 44 (57%) | 52% | $146.56 (+18.7%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1873 checks (lower is better): model 0.1256, Kalshi's price 0.1220.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 1823 checks: learner 0.1267, formula 0.1259, Kalshi's price 0.1236.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
