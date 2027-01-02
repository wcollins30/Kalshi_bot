# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T08:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 299 | 138 | -$359.43 (-11.9%) |  | -1.2c |  |
| catchup | ETH | 298 | 146 | -$111.86 (-3.7%) |  | -1.2c |  |
| catchup | SOL | 298 | 139 | -$227.47 (-7.5%) |  | -1.6c |  |
| catchup | **all** | 895 | 423 | -$698.76 (-7.7%) | -2.0 | -1.3c | -6.5 |
| level | BTC | 281 | 131 | -$247.72 (-8.7%) |  | -2.1c |  |
| level | ETH | 279 | 124 | -$89.93 (-3.2%) |  | -2.0c |  |
| level | SOL | 282 | 108 | -$463.55 (-16.1%) |  | -1.4c |  |
| level | **all** | 842 | 363 | -$801.20 (-9.3%) | -1.8 | -1.9c | -8.1 |
| lastmin | BTC | 47 | 10 | -$252.60 (-51.8%) |  |  |  |
| lastmin | ETH | 40 | 13 | $77.43 (+18.7%) |  |  |  |
| lastmin | SOL | 39 | 12 | -$54.24 (-13.5%) |  |  |  |
| lastmin | **all** | 126 | 35 | -$229.41 (-17.6%) | -1.1 |  |  |

Prices gone half a second later (do not count): catchup 252, level 244, lastmin 86.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1777 checks. Our level 0.1310, catch-up 0.1300, Kalshi 0.1297.
- ETH: 1746 checks. Our level 0.1273, catch-up 0.1275, Kalshi 0.1275.
- SOL: 1744 checks. Our level 0.1325, catch-up 0.1322, Kalshi 0.1322.

Index check: our copy of the target differed from Kalshi's by 0.0809 hundredths of a percent on average over 894 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
