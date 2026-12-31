# 15-minute ETH model bot: PAPER results

Last good check 2026-12-31T18:03 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 161 | 64 (40%) | 46% | $-90.01 (-5.4%) |
| missed | 50 | 28 (56%) | 50% | $116.07 (+22.7%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1091 checks (lower is better): model 0.1280, Kalshi's price 0.1249.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 1061 checks: learner 0.1284, formula 0.1277, Kalshi's price 0.1259.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
