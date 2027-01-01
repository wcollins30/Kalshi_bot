# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T22:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 258 | 115 | -$387.76 (-14.8%) |  | -1.3c |  |
| catchup | ETH | 257 | 127 | -$89.63 (-3.4%) |  | -0.8c |  |
| catchup | SOL | 257 | 115 | -$336.06 (-12.9%) |  | -1.7c |  |
| catchup | **all** | 772 | 357 | -$813.45 (-10.4%) | -2.6 | -1.3c | -5.9 |
| level | BTC | 241 | 114 | -$153.04 (-6.2%) |  | -2.1c |  |
| level | ETH | 242 | 113 | -$51.53 (-2.1%) |  | -1.9c |  |
| level | SOL | 242 | 91 | -$630.04 (-25.5%) |  | -1.3c |  |
| level | **all** | 725 | 318 | -$834.61 (-11.3%) | -2.2 | -1.8c | -7.1 |
| lastmin | BTC | 40 | 9 | -$216.25 (-52.2%) |  |  |  |
| lastmin | ETH | 34 | 9 | -$95.24 (-27.0%) |  |  |  |
| lastmin | SOL | 34 | 11 | -$77.69 (-22.2%) |  |  |  |
| lastmin | **all** | 108 | 29 | -$389.18 (-34.8%) | -2.6 |  |  |

Prices gone half a second later (do not count): catchup 214, level 209, lastmin 76.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1530 checks. Our level 0.1294, catch-up 0.1283, Kalshi 0.1281.
- ETH: 1498 checks. Our level 0.1253, catch-up 0.1262, Kalshi 0.1261.
- SOL: 1499 checks. Our level 0.1269, catch-up 0.1254, Kalshi 0.1259.

Index check: our copy of the target differed from Kalshi's by 0.0735 hundredths of a percent on average over 768 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
