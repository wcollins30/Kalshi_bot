# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T20:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 250 | 110 | -$395.69 (-15.6%) |  | -1.3c |  |
| catchup | ETH | 249 | 122 | -$107.47 (-4.3%) |  | -0.8c |  |
| catchup | SOL | 249 | 111 | -$339.63 (-13.5%) |  | -1.8c |  |
| catchup | **all** | 748 | 343 | -$842.79 (-11.1%) | -2.7 | -1.3c | -5.8 |
| level | BTC | 233 | 107 | -$240.80 (-10.2%) |  | -2.2c |  |
| level | ETH | 234 | 109 | -$36.52 (-1.5%) |  | -1.9c |  |
| level | SOL | 235 | 86 | -$666.64 (-27.8%) |  | -1.3c |  |
| level | **all** | 702 | 302 | -$943.96 (-13.2%) | -2.5 | -1.8c | -6.9 |
| lastmin | BTC | 39 | 9 | -$205.64 (-50.9%) |  |  |  |
| lastmin | ETH | 32 | 8 | -$87.78 (-26.5%) |  |  |  |
| lastmin | SOL | 33 | 11 | -$67.06 (-19.7%) |  |  |  |
| lastmin | **all** | 104 | 28 | -$360.48 (-33.5%) | -2.4 |  |  |

Prices gone half a second later (do not count): catchup 207, level 201, lastmin 73.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1484 checks. Our level 0.1284, catch-up 0.1269, Kalshi 0.1267.
- ETH: 1453 checks. Our level 0.1248, catch-up 0.1256, Kalshi 0.1254.
- SOL: 1453 checks. Our level 0.1256, catch-up 0.1239, Kalshi 0.1244.

Index check: our copy of the target differed from Kalshi's by 0.0737 hundredths of a percent on average over 744 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
