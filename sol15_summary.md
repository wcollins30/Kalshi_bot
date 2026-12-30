# 15-minute SOL model bot: PAPER results

Last good check 2026-12-30T18:03 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 79 | 33 (42%) | 52% | $-190.87 (-23.7%) |
| missed | 29 | 13 (45%) | 52% | $-40.97 (-13.9%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 556 checks (lower is better): model 0.1133, Kalshi's price 0.1087.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 528 checks: learner 0.1133, formula 0.1132, Kalshi's price 0.1127.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
