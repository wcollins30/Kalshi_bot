# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T05:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 103 | 52 | -$100.16 (-9.6%) |  | -1.8c |  |
| catchup | ETH | 103 | 50 | -$46.60 (-4.5%) |  | -0.6c |  |
| catchup | SOL | 102 | 45 | -$222.36 (-21.6%) |  | -2.2c |  |
| catchup | **all** | 308 | 147 | -$369.12 (-11.9%) | -1.9 | -1.5c | -4.4 |
| level | BTC | 93 | 46 | -$67.04 (-7.1%) |  | -2.8c |  |
| level | ETH | 97 | 43 | -$21.49 (-2.2%) |  | -1.6c |  |
| level | SOL | 93 | 34 | -$293.77 (-30.9%) |  | -1.7c |  |
| level | **all** | 283 | 123 | -$382.30 (-13.2%) | -1.7 | -2.1c | -5.2 |
| lastmin | BTC | 12 | 2 | -$89.22 (-71.3%) |  |  |  |
| lastmin | ETH | 11 | 1 | -$75.24 (-65.3%) |  |  |  |
| lastmin | SOL | 14 | 3 | -$85.53 (-58.8%) |  |  |  |
| lastmin | **all** | 37 | 6 | -$249.99 (-64.8%) | -3.8 |  |  |

Prices gone half a second later (do not count): catchup 95, level 82, lastmin 29.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 607 checks. Our level 0.1270, catch-up 0.1244, Kalshi 0.1244.
- ETH: 596 checks. Our level 0.1361, catch-up 0.1368, Kalshi 0.1361.
- SOL: 595 checks. Our level 0.1146, catch-up 0.1115, Kalshi 0.1124.

Index check: our copy of the target differed from Kalshi's by 0.0751 hundredths of a percent on average over 300 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
