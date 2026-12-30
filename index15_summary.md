# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T14:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 46 | 20 | -$110.14 (-23.7%) |  | -0.8c |  |
| catchup | ETH | 47 | 19 | -$62.44 (-13.1%) |  | -1.4c |  |
| catchup | SOL | 47 | 24 | -$52.02 (-11.0%) |  | -1.9c |  |
| catchup | **all** | 140 | 63 | -$224.60 (-15.9%) | -1.7 | -1.4c | -3.0 |
| level | BTC | 41 | 21 | -$6.55 (-1.6%) |  | -1.7c |  |
| level | ETH | 42 | 20 | $39.31 (+9.2%) |  | -1.9c |  |
| level | SOL | 42 | 19 | -$55.75 (-13.0%) |  | -2.2c |  |
| level | **all** | 125 | 60 | -$22.99 (-1.8%) | -0.2 | -1.9c | -3.2 |
| lastmin | BTC | 4 | 1 | -$31.02 (-75.6%) |  |  |  |
| lastmin | ETH | 4 | 1 | -$1.70 (-4.1%) |  |  |  |
| lastmin | SOL | 8 | 3 | -$22.62 (-27.4%) |  |  |  |
| lastmin | **all** | 16 | 5 | -$55.34 (-33.5%) | -1.0 |  |  |

Prices gone half a second later (do not count): catchup 37, level 33, lastmin 14.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 269 checks. Our level 0.1109, catch-up 0.1088, Kalshi 0.1099.
- ETH: 264 checks. Our level 0.1536, catch-up 0.1556, Kalshi 0.1549.
- SOL: 261 checks. Our level 0.0999, catch-up 0.0965, Kalshi 0.0989.

Index check: our copy of the target differed from Kalshi's by 0.0702 hundredths of a percent on average over 126 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
