# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T11:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 121 | 60 | -$121.08 (-9.9%) |  | -1.7c |  |
| catchup | ETH | 120 | 58 | -$34.27 (-2.8%) |  | -0.9c |  |
| catchup | SOL | 120 | 51 | -$283.54 (-23.3%) |  | -2.1c |  |
| catchup | **all** | 361 | 169 | -$438.89 (-12.0%) | -2.0 | -1.6c | -5.0 |
| level | BTC | 108 | 50 | -$125.79 (-11.5%) |  | -2.8c |  |
| level | ETH | 114 | 49 | -$41.14 (-3.5%) |  | -1.7c |  |
| level | SOL | 111 | 39 | -$384.43 (-33.8%) |  | -1.6c |  |
| level | **all** | 333 | 138 | -$551.36 (-16.2%) | -2.2 | -2.0c | -5.7 |
| lastmin | BTC | 13 | 2 | -$99.74 (-73.5%) |  |  |  |
| lastmin | ETH | 11 | 1 | -$75.24 (-65.3%) |  |  |  |
| lastmin | SOL | 14 | 3 | -$85.53 (-58.8%) |  |  |  |
| lastmin | **all** | 38 | 6 | -$260.51 (-65.7%) | -4.0 |  |  |

Prices gone half a second later (do not count): catchup 114, level 99, lastmin 30.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 712 checks. Our level 0.1253, catch-up 0.1228, Kalshi 0.1227.
- ETH: 701 checks. Our level 0.1344, catch-up 0.1347, Kalshi 0.1344.
- SOL: 697 checks. Our level 0.1117, catch-up 0.1084, Kalshi 0.1091.

Index check: our copy of the target differed from Kalshi's by 0.0735 hundredths of a percent on average over 354 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
