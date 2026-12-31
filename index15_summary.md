# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T00:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 84 | 39 | -$125.00 (-14.7%) |  | -1.4c |  |
| catchup | ETH | 84 | 41 | -$2.51 (-0.3%) |  | -1.0c |  |
| catchup | SOL | 83 | 38 | -$155.22 (-18.5%) |  | -1.8c |  |
| catchup | **all** | 251 | 118 | -$282.73 (-11.1%) | -1.6 | -1.4c | -3.8 |
| level | BTC | 77 | 38 | -$51.00 (-6.5%) |  | -2.9c |  |
| level | ETH | 79 | 33 | -$21.41 (-2.7%) |  | -1.7c |  |
| level | SOL | 76 | 28 | -$231.81 (-29.8%) |  | -1.6c |  |
| level | **all** | 232 | 99 | -$304.22 (-12.9%) | -1.5 | -2.0c | -4.5 |
| lastmin | BTC | 11 | 2 | -$78.73 (-68.6%) |  |  |  |
| lastmin | ETH | 8 | 1 | -$43.58 (-52.1%) |  |  |  |
| lastmin | SOL | 12 | 3 | -$64.32 (-51.7%) |  |  |  |
| lastmin | **all** | 31 | 6 | -$186.63 (-57.8%) | -2.9 |  |  |

Prices gone half a second later (do not count): catchup 74, level 64, lastmin 25.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 491 checks. Our level 0.1350, catch-up 0.1316, Kalshi 0.1319.
- ETH: 482 checks. Our level 0.1486, catch-up 0.1495, Kalshi 0.1483.
- SOL: 478 checks. Our level 0.1096, catch-up 0.1060, Kalshi 0.1073.

Index check: our copy of the target differed from Kalshi's by 0.0758 hundredths of a percent on average over 240 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
