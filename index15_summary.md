# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T10:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 117 | 57 | -$144.46 (-12.2%) |  | -1.8c |  |
| catchup | ETH | 116 | 56 | -$33.71 (-2.9%) |  | -0.7c |  |
| catchup | SOL | 116 | 50 | -$259.23 (-22.1%) |  | -2.3c |  |
| catchup | **all** | 349 | 163 | -$437.40 (-12.4%) | -2.0 | -1.6c | -5.1 |
| level | BTC | 104 | 50 | -$85.17 (-8.1%) |  | -2.8c |  |
| level | ETH | 110 | 47 | -$40.52 (-3.6%) |  | -1.5c |  |
| level | SOL | 107 | 38 | -$360.38 (-32.9%) |  | -1.7c |  |
| level | **all** | 321 | 135 | -$486.07 (-14.8%) | -1.9 | -2.0c | -5.6 |
| lastmin | BTC | 13 | 2 | -$99.74 (-73.5%) |  |  |  |
| lastmin | ETH | 11 | 1 | -$75.24 (-65.3%) |  |  |  |
| lastmin | SOL | 14 | 3 | -$85.53 (-58.8%) |  |  |  |
| lastmin | **all** | 38 | 6 | -$260.51 (-65.7%) | -4.0 |  |  |

Prices gone half a second later (do not count): catchup 110, level 95, lastmin 30.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 688 checks. Our level 0.1246, catch-up 0.1223, Kalshi 0.1222.
- ETH: 677 checks. Our level 0.1347, catch-up 0.1353, Kalshi 0.1350.
- SOL: 675 checks. Our level 0.1117, catch-up 0.1085, Kalshi 0.1092.

Index check: our copy of the target differed from Kalshi's by 0.0752 hundredths of a percent on average over 342 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
