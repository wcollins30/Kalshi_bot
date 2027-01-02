# 15-minute SOL model bot: PAPER results

Last good check 2027-01-02T11:04 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 311 | 130 (42%) | 51% | $-353.42 (-11.1%) |
| missed | 103 | 48 (47%) | 53% | $-116.39 (-11.1%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 2158 checks (lower is better): model 0.1277, Kalshi's price 0.1260.

Rule set before the first bet: judge once, at 500 settled bets. Keep it only if the bets made money after fees with t >= 2 AND the model's average miss is lower than Kalshi's. Otherwise drop it.

## The learner (watches only, never bets)

Average miss on the same 2100 checks: learner 0.1294, formula 0.1289, Kalshi's price 0.1282.

Rule set before its first check: judge once, after 2,000 windows (about three weeks). It earns pretend bets only if its average miss beats BOTH the formula and Kalshi's price, each with t >= 2 counted by day.
