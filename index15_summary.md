# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T12:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 220 | 97 | -$370.09 (-16.6%) |  | -1.3c |  |
| catchup | ETH | 220 | 110 | -$52.00 (-2.3%) |  | -0.9c |  |
| catchup | SOL | 219 | 100 | -$240.54 (-10.8%) |  | -1.7c |  |
| catchup | **all** | 659 | 307 | -$662.63 (-9.9%) | -2.3 | -1.3c | -5.6 |
| level | BTC | 205 | 98 | -$133.38 (-6.4%) |  | -2.0c |  |
| level | ETH | 207 | 97 | -$24.13 (-1.1%) |  | -2.0c |  |
| level | SOL | 207 | 75 | -$613.56 (-29.0%) |  | -1.4c |  |
| level | **all** | 619 | 270 | -$771.07 (-12.2%) | -2.2 | -1.8c | -7.3 |
| lastmin | BTC | 37 | 9 | -$184.36 (-48.2%) |  |  |  |
| lastmin | ETH | 30 | 7 | -$86.69 (-27.8%) |  |  |  |
| lastmin | SOL | 28 | 11 | -$14.49 (-5.0%) |  |  |  |
| lastmin | **all** | 95 | 27 | -$285.54 (-29.1%) | -2.0 |  |  |

Prices gone half a second later (do not count): catchup 181, level 180, lastmin 66.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1305 checks. Our level 0.1293, catch-up 0.1279, Kalshi 0.1276.
- ETH: 1281 checks. Our level 0.1256, catch-up 0.1267, Kalshi 0.1261.
- SOL: 1281 checks. Our level 0.1255, catch-up 0.1234, Kalshi 0.1237.

Index check: our copy of the target differed from Kalshi's by 0.0741 hundredths of a percent on average over 654 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
