# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T10:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 115 | 57 | -$123.94 (-10.7%) |  | -1.7c |  |
| catchup | ETH | 114 | 56 | -$13.52 (-1.2%) |  | -0.8c |  |
| catchup | SOL | 114 | 49 | -$263.51 (-22.8%) |  | -2.3c |  |
| catchup | **all** | 343 | 162 | -$400.97 (-11.6%) | -1.9 | -1.6c | -5.0 |
| level | BTC | 102 | 50 | -$64.72 (-6.2%) |  | -2.8c |  |
| level | ETH | 108 | 47 | -$19.99 (-1.8%) |  | -1.6c |  |
| level | SOL | 105 | 38 | -$339.48 (-31.6%) |  | -1.6c |  |
| level | **all** | 315 | 135 | -$424.19 (-13.2%) | -1.7 | -2.0c | -5.4 |
| lastmin | BTC | 13 | 2 | -$99.74 (-73.5%) |  |  |  |
| lastmin | ETH | 11 | 1 | -$75.24 (-65.3%) |  |  |  |
| lastmin | SOL | 14 | 3 | -$85.53 (-58.8%) |  |  |  |
| lastmin | **all** | 38 | 6 | -$260.51 (-65.7%) | -4.0 |  |  |

Prices gone half a second later (do not count): catchup 109, level 93, lastmin 30.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 677 checks. Our level 0.1248, catch-up 0.1226, Kalshi 0.1226.
- ETH: 666 checks. Our level 0.1328, catch-up 0.1334, Kalshi 0.1331.
- SOL: 663 checks. Our level 0.1124, catch-up 0.1094, Kalshi 0.1100.

Index check: our copy of the target differed from Kalshi's by 0.0755 hundredths of a percent on average over 336 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
