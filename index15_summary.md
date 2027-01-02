# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T03:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 277 | 124 | -$412.23 (-14.7%) |  | -1.2c |  |
| catchup | ETH | 276 | 134 | -$143.84 (-5.1%) |  | -1.1c |  |
| catchup | SOL | 276 | 124 | -$327.00 (-11.7%) |  | -1.6c |  |
| catchup | **all** | 829 | 382 | -$883.07 (-10.5%) | -2.7 | -1.3c | -6.3 |
| level | BTC | 260 | 120 | -$198.02 (-7.5%) |  | -2.1c |  |
| level | ETH | 260 | 118 | -$56.75 (-2.1%) |  | -1.9c |  |
| level | SOL | 261 | 98 | -$606.81 (-22.8%) |  | -1.4c |  |
| level | **all** | 781 | 336 | -$861.58 (-10.8%) | -2.0 | -1.9c | -7.6 |
| lastmin | BTC | 41 | 9 | -$226.57 (-53.4%) |  |  |  |
| lastmin | ETH | 37 | 12 | -$0.18 (-0.0%) |  |  |  |
| lastmin | SOL | 34 | 11 | -$77.69 (-22.2%) |  |  |  |
| lastmin | **all** | 112 | 32 | -$304.44 (-26.3%) | -1.8 |  |  |

Prices gone half a second later (do not count): catchup 234, level 224, lastmin 78.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1646 checks. Our level 0.1296, catch-up 0.1287, Kalshi 0.1284.
- ETH: 1615 checks. Our level 0.1263, catch-up 0.1269, Kalshi 0.1269.
- SOL: 1616 checks. Our level 0.1291, catch-up 0.1281, Kalshi 0.1284.

Index check: our copy of the target differed from Kalshi's by 0.0787 hundredths of a percent on average over 828 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
