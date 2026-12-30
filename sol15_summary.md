# 15-minute SOL model bot: PAPER results

Last good check 2026-12-30T13:03 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 60 | 25 (42%) | 51% | $-117.60 (-19.2%) |
| missed | 19 | 8 (42%) | 50% | $-17.63 (-9.1%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 425 checks (lower is better): model 0.1154, Kalshi's price 0.1106.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 400 checks: learner 0.1179, formula 0.1166, Kalshi's price 0.1162.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
