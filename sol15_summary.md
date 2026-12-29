# 15-minute SOL model bot: PAPER results

Last good check 2026-12-29T23:11 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 12 | 6 (50%) | 50% | $-13.22 (-10.8%) |
| missed | 2 | 0 (0%) | 31% | $-20.80 (-100.0%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 86 checks (lower is better): model 0.1525, Kalshi's price 0.1486.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 78 checks: learner 0.1697, formula 0.1629, Kalshi's price 0.1631.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
