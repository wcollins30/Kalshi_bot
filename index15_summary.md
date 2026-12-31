# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T02:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 93 | 44 | -$133.25 (-14.2%) |  | -1.7c |  |
| catchup | ETH | 93 | 44 | -$31.64 (-3.4%) |  | -0.6c |  |
| catchup | SOL | 92 | 41 | -$189.02 (-20.3%) |  | -1.9c |  |
| catchup | **all** | 278 | 129 | -$353.91 (-12.6%) | -1.9 | -1.4c | -4.0 |
| level | BTC | 85 | 42 | -$49.45 (-5.7%) |  | -2.9c |  |
| level | ETH | 89 | 38 | -$23.10 (-2.5%) |  | -1.8c |  |
| level | SOL | 84 | 31 | -$260.44 (-30.3%) |  | -1.7c |  |
| level | **all** | 258 | 111 | -$332.99 (-12.6%) | -1.5 | -2.2c | -5.0 |
| lastmin | BTC | 12 | 2 | -$89.22 (-71.3%) |  |  |  |
| lastmin | ETH | 9 | 1 | -$54.03 (-57.5%) |  |  |  |
| lastmin | SOL | 12 | 3 | -$64.32 (-51.7%) |  |  |  |
| lastmin | **all** | 33 | 6 | -$207.57 (-60.4%) | -3.2 |  |  |

Prices gone half a second later (do not count): catchup 85, level 74, lastmin 26.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 548 checks. Our level 0.1327, catch-up 0.1299, Kalshi 0.1299.
- ETH: 537 checks. Our level 0.1428, catch-up 0.1436, Kalshi 0.1426.
- SOL: 536 checks. Our level 0.1122, catch-up 0.1091, Kalshi 0.1101.

Index check: our copy of the target differed from Kalshi's by 0.0766 hundredths of a percent on average over 270 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
