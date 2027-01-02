# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T11:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 309 | 142 | -$374.17 (-12.0%) |  | -1.2c |  |
| catchup | ETH | 308 | 150 | -$112.78 (-3.6%) |  | -1.2c |  |
| catchup | SOL | 308 | 143 | -$228.53 (-7.3%) |  | -1.6c |  |
| catchup | **all** | 925 | 435 | -$715.48 (-7.6%) | -2.1 | -1.3c | -6.8 |
| level | BTC | 291 | 138 | -$211.24 (-7.1%) |  | -2.2c |  |
| level | ETH | 289 | 130 | -$89.37 (-3.0%) |  | -2.0c |  |
| level | SOL | 292 | 113 | -$463.60 (-15.5%) |  | -1.4c |  |
| level | **all** | 872 | 381 | -$764.21 (-8.6%) | -1.7 | -1.9c | -8.4 |
| lastmin | BTC | 48 | 11 | -$235.76 (-47.4%) |  |  |  |
| lastmin | ETH | 41 | 13 | $66.98 (+15.8%) |  |  |  |
| lastmin | SOL | 39 | 12 | -$54.24 (-13.5%) |  |  |  |
| lastmin | **all** | 128 | 36 | -$223.02 (-16.8%) | -1.1 |  |  |

Prices gone half a second later (do not count): catchup 254, level 249, lastmin 87.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1836 checks. Our level 0.1319, catch-up 0.1310, Kalshi 0.1307.
- ETH: 1805 checks. Our level 0.1284, catch-up 0.1284, Kalshi 0.1285.
- SOL: 1804 checks. Our level 0.1332, catch-up 0.1331, Kalshi 0.1331.

Index check: our copy of the target differed from Kalshi's by 0.0797 hundredths of a percent on average over 924 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
