# 15-minute ETH model bot: PAPER results

Last good check 2026-12-30T14:03 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 63 | 27 (43%) | 51% | $4.62 (+0.7%) |
| missed | 16 | 8 (50%) | 52% | $-13.59 (-8.4%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 447 checks (lower is better): model 0.1495, Kalshi's price 0.1454.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 430 checks: learner 0.1533, formula 0.1500, Kalshi's price 0.1483.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
