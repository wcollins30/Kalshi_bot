# 15-minute BTC model bot: PAPER results

Last good check 2026-12-30T03:44 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 33 | 20 (61%) | 63% | $18.77 (+5.6%) |
| missed | 12 | 8 (67%) | 67% | $7.32 (+6.1%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 217 checks (lower is better): model 0.1452, Kalshi's price 0.1344.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 199 checks: learner 0.1527, formula 0.1490, Kalshi's price 0.1377.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
