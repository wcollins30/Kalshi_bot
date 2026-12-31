# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T11:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 119 | 58 | -$147.85 (-12.3%) |  | -1.6c |  |
| catchup | ETH | 118 | 57 | -$36.99 (-3.1%) |  | -0.9c |  |
| catchup | SOL | 118 | 50 | -$280.11 (-23.4%) |  | -2.2c |  |
| catchup | **all** | 355 | 165 | -$464.95 (-12.9%) | -2.2 | -1.5c | -4.9 |
| level | BTC | 106 | 50 | -$105.73 (-9.8%) |  | -2.7c |  |
| level | ETH | 112 | 48 | -$35.18 (-3.1%) |  | -1.6c |  |
| level | SOL | 109 | 38 | -$380.99 (-34.1%) |  | -1.5c |  |
| level | **all** | 327 | 136 | -$521.90 (-15.6%) | -2.1 | -1.9c | -5.5 |
| lastmin | BTC | 13 | 2 | -$99.74 (-73.5%) |  |  |  |
| lastmin | ETH | 11 | 1 | -$75.24 (-65.3%) |  |  |  |
| lastmin | SOL | 14 | 3 | -$85.53 (-58.8%) |  |  |  |
| lastmin | **all** | 38 | 6 | -$260.51 (-65.7%) | -4.0 |  |  |

Prices gone half a second later (do not count): catchup 112, level 97, lastmin 30.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 700 checks. Our level 0.1245, catch-up 0.1219, Kalshi 0.1219.
- ETH: 689 checks. Our level 0.1352, catch-up 0.1356, Kalshi 0.1353.
- SOL: 686 checks. Our level 0.1118, catch-up 0.1084, Kalshi 0.1092.

Index check: our copy of the target differed from Kalshi's by 0.0743 hundredths of a percent on average over 348 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
