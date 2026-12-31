# 15-minute SOL model bot: PAPER results

Last good check 2026-12-31T13:33 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 143 | 55 (38%) | 50% | $-358.01 (-24.5%) |
| missed | 50 | 23 (46%) | 54% | $-68.18 (-13.4%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 989 checks (lower is better): model 0.1178, Kalshi's price 0.1139.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 956 checks: learner 0.1175, formula 0.1183, Kalshi's price 0.1168.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
