# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T04:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 99 | 48 | -$124.37 (-12.4%) |  | -1.7c |  |
| catchup | ETH | 99 | 47 | -$46.82 (-4.7%) |  | -0.5c |  |
| catchup | SOL | 98 | 42 | -$230.15 (-23.2%) |  | -2.0c |  |
| catchup | **all** | 296 | 137 | -$401.34 (-13.4%) | -2.1 | -1.4c | -4.0 |
| level | BTC | 90 | 45 | -$49.31 (-5.4%) |  | -2.7c |  |
| level | ETH | 93 | 40 | -$23.10 (-2.4%) |  | -1.7c |  |
| level | SOL | 89 | 33 | -$265.07 (-29.1%) |  | -1.7c |  |
| level | **all** | 272 | 118 | -$337.48 (-12.2%) | -1.5 | -2.1c | -5.1 |
| lastmin | BTC | 12 | 2 | -$89.22 (-71.3%) |  |  |  |
| lastmin | ETH | 11 | 1 | -$75.24 (-65.3%) |  |  |  |
| lastmin | SOL | 14 | 3 | -$85.53 (-58.8%) |  |  |  |
| lastmin | **all** | 37 | 6 | -$249.99 (-64.8%) | -3.8 |  |  |

Prices gone half a second later (do not count): catchup 90, level 78, lastmin 29.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 583 checks. Our level 0.1276, catch-up 0.1251, Kalshi 0.1251.
- ETH: 572 checks. Our level 0.1379, catch-up 0.1388, Kalshi 0.1380.
- SOL: 572 checks. Our level 0.1150, catch-up 0.1121, Kalshi 0.1131.

Index check: our copy of the target differed from Kalshi's by 0.0749 hundredths of a percent on average over 288 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
