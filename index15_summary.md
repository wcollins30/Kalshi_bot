# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T13:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 127 | 63 | -$134.02 (-10.4%) |  | -1.8c |  |
| catchup | ETH | 126 | 60 | -$69.83 (-5.5%) |  | -0.7c |  |
| catchup | SOL | 126 | 55 | -$267.57 (-21.0%) |  | -2.2c |  |
| catchup | **all** | 379 | 178 | -$471.42 (-12.3%) | -2.2 | -1.5c | -5.1 |
| level | BTC | 113 | 53 | -$126.44 (-11.0%) |  | -2.7c |  |
| level | ETH | 119 | 51 | -$68.15 (-5.6%) |  | -1.6c |  |
| level | SOL | 115 | 43 | -$342.96 (-29.1%) |  | -1.8c |  |
| level | **all** | 347 | 147 | -$537.55 (-15.2%) | -2.1 | -2.0c | -6.0 |
| lastmin | BTC | 13 | 2 | -$99.74 (-73.5%) |  |  |  |
| lastmin | ETH | 12 | 1 | -$85.66 (-68.2%) |  |  |  |
| lastmin | SOL | 14 | 3 | -$85.53 (-58.8%) |  |  |  |
| lastmin | **all** | 39 | 6 | -$270.93 (-66.6%) | -4.2 |  |  |

Prices gone half a second later (do not count): catchup 118, level 103, lastmin 31.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 748 checks. Our level 0.1213, catch-up 0.1187, Kalshi 0.1186.
- ETH: 737 checks. Our level 0.1305, catch-up 0.1304, Kalshi 0.1301.
- SOL: 730 checks. Our level 0.1140, catch-up 0.1111, Kalshi 0.1116.

Index check: our copy of the target differed from Kalshi's by 0.0738 hundredths of a percent on average over 372 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
