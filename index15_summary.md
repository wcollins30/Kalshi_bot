# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T01:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 269 | 119 | -$428.94 (-15.7%) |  | -1.2c |  |
| catchup | ETH | 268 | 131 | -$121.95 (-4.5%) |  | -1.0c |  |
| catchup | SOL | 269 | 122 | -$305.92 (-11.2%) |  | -1.7c |  |
| catchup | **all** | 806 | 372 | -$856.81 (-10.5%) | -2.7 | -1.3c | -6.2 |
| level | BTC | 252 | 117 | -$187.02 (-7.3%) |  | -2.1c |  |
| level | ETH | 252 | 115 | -$83.36 (-3.2%) |  | -2.0c |  |
| level | SOL | 254 | 94 | -$685.16 (-26.4%) |  | -1.3c |  |
| level | **all** | 758 | 326 | -$955.54 (-12.4%) | -2.4 | -1.9c | -7.5 |
| lastmin | BTC | 40 | 9 | -$216.25 (-52.2%) |  |  |  |
| lastmin | ETH | 36 | 11 | -$65.69 (-17.6%) |  |  |  |
| lastmin | SOL | 34 | 11 | -$77.69 (-22.2%) |  |  |  |
| lastmin | **all** | 110 | 31 | -$359.63 (-31.6%) | -2.4 |  |  |

Prices gone half a second later (do not count): catchup 224, level 220, lastmin 77.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1599 checks. Our level 0.1285, catch-up 0.1274, Kalshi 0.1272.
- ETH: 1568 checks. Our level 0.1255, catch-up 0.1262, Kalshi 0.1262.
- SOL: 1569 checks. Our level 0.1275, catch-up 0.1263, Kalshi 0.1267.

Index check: our copy of the target differed from Kalshi's by 0.0782 hundredths of a percent on average over 804 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
