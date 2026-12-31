# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T19:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 150 | 72 | -$168.49 (-11.1%) |  | -1.6c |  |
| catchup | ETH | 150 | 77 | $25.64 (+1.7%) |  | -0.8c |  |
| catchup | SOL | 149 | 66 | -$253.81 (-16.8%) |  | -1.9c |  |
| catchup | **all** | 449 | 215 | -$396.66 (-8.7%) | -1.6 | -1.5c | -5.0 |
| level | BTC | 136 | 61 | -$180.78 (-13.1%) |  | -2.6c |  |
| level | ETH | 141 | 62 | -$53.98 (-3.8%) |  | -1.7c |  |
| level | SOL | 137 | 50 | -$400.42 (-28.5%) |  | -1.5c |  |
| level | **all** | 414 | 173 | -$635.18 (-15.0%) | -2.2 | -1.9c | -6.3 |
| lastmin | BTC | 19 | 3 | -$140.63 (-70.8%) |  |  |  |
| lastmin | ETH | 18 | 3 | -$53.87 (-28.7%) |  |  |  |
| lastmin | SOL | 20 | 6 | -$47.76 (-23.1%) |  |  |  |
| lastmin | **all** | 57 | 12 | -$242.26 (-40.8%) | -2.2 |  |  |

Prices gone half a second later (do not count): catchup 134, level 126, lastmin 38.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 889 checks. Our level 0.1222, catch-up 0.1200, Kalshi 0.1197.
- ETH: 873 checks. Our level 0.1296, catch-up 0.1295, Kalshi 0.1293.
- SOL: 870 checks. Our level 0.1197, catch-up 0.1173, Kalshi 0.1177.

Index check: our copy of the target differed from Kalshi's by 0.0868 hundredths of a percent on average over 444 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
