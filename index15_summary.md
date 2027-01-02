# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T08:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 297 | 136 | -$375.41 (-12.5%) |  | -1.2c |  |
| catchup | ETH | 296 | 145 | -$115.24 (-3.8%) |  | -1.1c |  |
| catchup | SOL | 296 | 137 | -$255.00 (-8.5%) |  | -1.6c |  |
| catchup | **all** | 889 | 418 | -$745.65 (-8.3%) | -2.2 | -1.3c | -6.5 |
| level | BTC | 280 | 130 | -$252.73 (-8.9%) |  | -2.1c |  |
| level | ETH | 277 | 123 | -$83.20 (-2.9%) |  | -1.9c |  |
| level | SOL | 280 | 107 | -$467.71 (-16.4%) |  | -1.4c |  |
| level | **all** | 837 | 360 | -$803.64 (-9.4%) | -1.8 | -1.9c | -8.0 |
| lastmin | BTC | 46 | 10 | -$242.08 (-50.7%) |  |  |  |
| lastmin | ETH | 39 | 12 | -$21.01 (-5.2%) |  |  |  |
| lastmin | SOL | 39 | 12 | -$54.24 (-13.5%) |  |  |  |
| lastmin | **all** | 124 | 34 | -$317.33 (-24.7%) | -1.8 |  |  |

Prices gone half a second later (do not count): catchup 251, level 241, lastmin 85.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1765 checks. Our level 0.1312, catch-up 0.1302, Kalshi 0.1299.
- ETH: 1734 checks. Our level 0.1252, catch-up 0.1253, Kalshi 0.1253.
- SOL: 1733 checks. Our level 0.1325, catch-up 0.1323, Kalshi 0.1324.

Index check: our copy of the target differed from Kalshi's by 0.0804 hundredths of a percent on average over 888 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
