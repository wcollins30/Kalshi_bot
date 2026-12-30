# 15-minute SOL model bot: PAPER results

Last good check 2026-12-30T05:03 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 32 | 14 (44%) | 52% | $-81.87 (-25.2%) |
| missed | 11 | 5 (45%) | 53% | $-10.13 (-9.1%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 220 checks (lower is better): model 0.1253, Kalshi's price 0.1172.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 202 checks: learner 0.1317, formula 0.1269, Kalshi's price 0.1258.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
