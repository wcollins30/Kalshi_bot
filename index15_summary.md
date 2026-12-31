# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T00:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 86 | 41 | -$112.04 (-12.9%) |  | -1.3c |  |
| catchup | ETH | 86 | 41 | -$23.10 (-2.6%) |  | -0.8c |  |
| catchup | SOL | 85 | 39 | -$150.78 (-17.5%) |  | -1.8c |  |
| catchup | **all** | 257 | 121 | -$285.92 (-11.0%) | -1.6 | -1.3c | -3.6 |
| level | BTC | 78 | 38 | -$60.86 (-7.7%) |  | -2.9c |  |
| level | ETH | 81 | 34 | -$25.03 (-3.0%) |  | -1.6c |  |
| level | SOL | 78 | 28 | -$252.15 (-31.6%) |  | -1.7c |  |
| level | **all** | 237 | 100 | -$338.04 (-14.0%) | -1.6 | -2.1c | -4.7 |
| lastmin | BTC | 12 | 2 | -$89.22 (-71.3%) |  |  |  |
| lastmin | ETH | 8 | 1 | -$43.58 (-52.1%) |  |  |  |
| lastmin | SOL | 12 | 3 | -$64.32 (-51.7%) |  |  |  |
| lastmin | **all** | 32 | 6 | -$197.12 (-59.2%) | -3.1 |  |  |

Prices gone half a second later (do not count): catchup 77, level 65, lastmin 26.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 502 checks. Our level 0.1369, catch-up 0.1335, Kalshi 0.1336.
- ETH: 492 checks. Our level 0.1468, catch-up 0.1476, Kalshi 0.1465.
- SOL: 489 checks. Our level 0.1108, catch-up 0.1068, Kalshi 0.1080.

Index check: our copy of the target differed from Kalshi's by 0.0763 hundredths of a percent on average over 246 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
