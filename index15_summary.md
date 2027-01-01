# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T21:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 256 | 114 | -$394.10 (-15.2%) |  | -1.3c |  |
| catchup | ETH | 255 | 125 | -$115.16 (-4.5%) |  | -0.9c |  |
| catchup | SOL | 255 | 115 | -$315.98 (-12.2%) |  | -1.7c |  |
| catchup | **all** | 766 | 354 | -$825.24 (-10.6%) | -2.7 | -1.3c | -5.9 |
| level | BTC | 239 | 112 | -$186.16 (-7.7%) |  | -2.2c |  |
| level | ETH | 240 | 112 | -$54.86 (-2.2%) |  | -1.9c |  |
| level | SOL | 240 | 90 | -$640.69 (-26.2%) |  | -1.3c |  |
| level | **all** | 719 | 314 | -$881.71 (-12.0%) | -2.3 | -1.8c | -7.0 |
| lastmin | BTC | 40 | 9 | -$216.25 (-52.2%) |  |  |  |
| lastmin | ETH | 34 | 9 | -$95.24 (-27.0%) |  |  |  |
| lastmin | SOL | 33 | 11 | -$67.06 (-19.7%) |  |  |  |
| lastmin | **all** | 107 | 29 | -$378.55 (-34.2%) | -2.5 |  |  |

Prices gone half a second later (do not count): catchup 212, level 208, lastmin 75.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1518 checks. Our level 0.1285, catch-up 0.1273, Kalshi 0.1271.
- ETH: 1486 checks. Our level 0.1241, catch-up 0.1249, Kalshi 0.1248.
- SOL: 1487 checks. Our level 0.1256, catch-up 0.1241, Kalshi 0.1246.

Index check: our copy of the target differed from Kalshi's by 0.0735 hundredths of a percent on average over 762 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
