# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T21:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 72 | 33 | -$117.81 (-16.2%) |  | -1.2c |  |
| catchup | ETH | 72 | 34 | -$36.25 (-5.0%) |  | -0.8c |  |
| catchup | SOL | 71 | 34 | -$105.04 (-14.6%) |  | -1.4c |  |
| catchup | **all** | 215 | 101 | -$259.10 (-11.9%) | -1.6 | -1.2c | -3.1 |
| level | BTC | 65 | 37 | $59.66 (+9.0%) |  | -2.4c |  |
| level | ETH | 68 | 32 | $57.85 (+8.3%) |  | -1.5c |  |
| level | SOL | 64 | 25 | -$172.10 (-26.3%) |  | -1.8c |  |
| level | **all** | 197 | 94 | -$54.59 (-2.7%) | -0.3 | -1.9c | -3.9 |
| lastmin | BTC | 9 | 2 | -$57.57 (-61.5%) |  |  |  |
| lastmin | ETH | 6 | 1 | -$22.52 (-36.0%) |  |  |  |
| lastmin | SOL | 12 | 3 | -$64.32 (-51.7%) |  |  |  |
| lastmin | **all** | 27 | 6 | -$144.41 (-51.5%) | -2.3 |  |  |

Prices gone half a second later (do not count): catchup 65, level 58, lastmin 22.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 423 checks. Our level 0.1292, catch-up 0.1269, Kalshi 0.1274.
- ETH: 415 checks. Our level 0.1468, catch-up 0.1488, Kalshi 0.1472.
- SOL: 411 checks. Our level 0.1102, catch-up 0.1082, Kalshi 0.1096.

Index check: our copy of the target differed from Kalshi's by 0.0730 hundredths of a percent on average over 204 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
