# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T21:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 254 | 113 | -$389.70 (-15.1%) |  | -1.3c |  |
| catchup | ETH | 253 | 125 | -$94.47 (-3.7%) |  | -0.8c |  |
| catchup | SOL | 253 | 115 | -$295.44 (-11.5%) |  | -1.7c |  |
| catchup | **all** | 760 | 353 | -$779.61 (-10.1%) | -2.5 | -1.3c | -5.8 |
| level | BTC | 237 | 111 | -$179.12 (-7.4%) |  | -2.1c |  |
| level | ETH | 238 | 112 | -$33.90 (-1.4%) |  | -1.8c |  |
| level | SOL | 239 | 90 | -$630.32 (-25.8%) |  | -1.2c |  |
| level | **all** | 714 | 313 | -$843.34 (-11.6%) | -2.2 | -1.8c | -6.8 |
| lastmin | BTC | 40 | 9 | -$216.25 (-52.2%) |  |  |  |
| lastmin | ETH | 34 | 9 | -$95.24 (-27.0%) |  |  |  |
| lastmin | SOL | 33 | 11 | -$67.06 (-19.7%) |  |  |  |
| lastmin | **all** | 107 | 29 | -$378.55 (-34.2%) | -2.5 |  |  |

Prices gone half a second later (do not count): catchup 212, level 206, lastmin 75.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1508 checks. Our level 0.1292, catch-up 0.1279, Kalshi 0.1277.
- ETH: 1477 checks. Our level 0.1247, catch-up 0.1255, Kalshi 0.1254.
- SOL: 1477 checks. Our level 0.1262, catch-up 0.1247, Kalshi 0.1252.

Index check: our copy of the target differed from Kalshi's by 0.0734 hundredths of a percent on average over 756 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
