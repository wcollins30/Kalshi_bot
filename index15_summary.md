# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T03:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 95 | 45 | -$137.43 (-14.3%) |  | -1.7c |  |
| catchup | ETH | 95 | 45 | -$39.46 (-4.1%) |  | -0.5c |  |
| catchup | SOL | 94 | 41 | -$209.45 (-22.0%) |  | -1.9c |  |
| catchup | **all** | 284 | 131 | -$386.34 (-13.4%) | -2.0 | -1.4c | -3.9 |
| level | BTC | 87 | 42 | -$70.41 (-8.0%) |  | -2.8c |  |
| level | ETH | 90 | 38 | -$33.55 (-3.6%) |  | -1.8c |  |
| level | SOL | 86 | 31 | -$281.22 (-31.9%) |  | -1.6c |  |
| level | **all** | 263 | 111 | -$385.18 (-14.3%) | -1.7 | -2.1c | -4.9 |
| lastmin | BTC | 12 | 2 | -$89.22 (-71.3%) |  |  |  |
| lastmin | ETH | 10 | 1 | -$64.71 (-61.8%) |  |  |  |
| lastmin | SOL | 13 | 3 | -$74.86 (-55.5%) |  |  |  |
| lastmin | **all** | 35 | 6 | -$228.79 (-62.7%) | -3.5 |  |  |

Prices gone half a second later (do not count): catchup 87, level 77, lastmin 28.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 560 checks. Our level 0.1310, catch-up 0.1283, Kalshi 0.1283.
- ETH: 549 checks. Our level 0.1411, catch-up 0.1416, Kalshi 0.1407.
- SOL: 548 checks. Our level 0.1114, catch-up 0.1082, Kalshi 0.1092.

Index check: our copy of the target differed from Kalshi's by 0.0754 hundredths of a percent on average over 276 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
