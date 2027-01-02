# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T09:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 303 | 139 | -$382.10 (-12.4%) |  | -1.2c |  |
| catchup | ETH | 302 | 147 | -$103.16 (-3.4%) |  | -1.2c |  |
| catchup | SOL | 302 | 141 | -$208.82 (-6.8%) |  | -1.6c |  |
| catchup | **all** | 907 | 427 | -$694.08 (-7.6%) | -2.0 | -1.3c | -6.6 |
| level | BTC | 285 | 135 | -$212.06 (-7.3%) |  | -2.2c |  |
| level | ETH | 283 | 127 | -$75.66 (-2.6%) |  | -2.0c |  |
| level | SOL | 286 | 111 | -$444.39 (-15.2%) |  | -1.3c |  |
| level | **all** | 854 | 373 | -$732.11 (-8.4%) | -1.6 | -1.9c | -8.2 |
| lastmin | BTC | 47 | 10 | -$252.60 (-51.8%) |  |  |  |
| lastmin | ETH | 41 | 13 | $66.98 (+15.8%) |  |  |  |
| lastmin | SOL | 39 | 12 | -$54.24 (-13.5%) |  |  |  |
| lastmin | **all** | 127 | 35 | -$239.86 (-18.2%) | -1.2 |  |  |

Prices gone half a second later (do not count): catchup 252, level 245, lastmin 87.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1801 checks. Our level 0.1320, catch-up 0.1311, Kalshi 0.1308.
- ETH: 1770 checks. Our level 0.1295, catch-up 0.1297, Kalshi 0.1297.
- SOL: 1768 checks. Our level 0.1325, catch-up 0.1323, Kalshi 0.1323.

Index check: our copy of the target differed from Kalshi's by 0.0803 hundredths of a percent on average over 906 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
