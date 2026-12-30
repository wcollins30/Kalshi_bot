# 15-minute SOL model bot: PAPER results

Last good check 2026-12-30T14:33 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 66 | 30 (45%) | 53% | $-109.91 (-16.4%) |
| missed | 23 | 11 (48%) | 54% | $-16.85 (-7.2%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 465 checks (lower is better): model 0.1142, Kalshi's price 0.1096.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 439 checks: learner 0.1151, formula 0.1139, Kalshi's price 0.1140.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
