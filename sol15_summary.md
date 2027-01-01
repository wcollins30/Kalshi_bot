# 15-minute SOL model bot: PAPER results

Last good check 2027-01-01T08:04 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 213 | 82 (38%) | 51% | $-507.37 (-23.4%) |
| missed | 69 | 32 (46%) | 54% | $-76.83 (-11.0%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1472 checks (lower is better): model 0.1237, Kalshi's price 0.1197.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 1426 checks: learner 0.1237, formula 0.1245, Kalshi's price 0.1219.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
