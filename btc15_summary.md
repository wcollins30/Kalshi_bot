# 15-minute Bitcoin model bot: PAPER results

Last good check 2026-12-29T19:53 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 3 | 2 (67%) | 71% | $0.05 (+0.2%) |
| missed | 2 | 1 (50%) | 65% | $-4.41 (-21.6%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 20 checks (lower is better): model 0.1094, Kalshi's price 0.1054.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 16 checks: learner 0.1081, formula 0.1075, Kalshi's price 0.1030.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
