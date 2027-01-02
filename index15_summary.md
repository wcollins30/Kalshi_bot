# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T09:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 301 | 139 | -$361.71 (-11.9%) |  | -1.1c |  |
| catchup | ETH | 300 | 147 | -$82.66 (-2.7%) |  | -1.2c |  |
| catchup | SOL | 300 | 139 | -$247.59 (-8.1%) |  | -1.6c |  |
| catchup | **all** | 901 | 425 | -$691.96 (-7.6%) | -2.0 | -1.3c | -6.5 |
| level | BTC | 283 | 133 | -$226.01 (-7.9%) |  | -2.2c |  |
| level | ETH | 281 | 125 | -$90.27 (-3.1%) |  | -2.0c |  |
| level | SOL | 284 | 109 | -$457.39 (-15.8%) |  | -1.4c |  |
| level | **all** | 848 | 367 | -$773.67 (-9.0%) | -1.7 | -1.9c | -8.1 |
| lastmin | BTC | 47 | 10 | -$252.60 (-51.8%) |  |  |  |
| lastmin | ETH | 40 | 13 | $77.43 (+18.7%) |  |  |  |
| lastmin | SOL | 39 | 12 | -$54.24 (-13.5%) |  |  |  |
| lastmin | **all** | 126 | 35 | -$229.41 (-17.6%) | -1.1 |  |  |

Prices gone half a second later (do not count): catchup 252, level 245, lastmin 86.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1789 checks. Our level 0.1311, catch-up 0.1302, Kalshi 0.1299.
- ETH: 1758 checks. Our level 0.1285, catch-up 0.1287, Kalshi 0.1287.
- SOL: 1756 checks. Our level 0.1323, catch-up 0.1320, Kalshi 0.1320.

Index check: our copy of the target differed from Kalshi's by 0.0805 hundredths of a percent on average over 900 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
