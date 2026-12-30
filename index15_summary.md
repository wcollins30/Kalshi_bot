# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T05:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 9 | 7 | $34.86 (+38.7%) |  | +0.1c |  |
| catchup | ETH | 9 | 4 | -$3.10 (-3.4%) |  | -0.8c |  |
| catchup | SOL | 9 | 5 | -$5.57 (-6.1%) |  | -1.1c |  |
| catchup | **all** | 27 | 16 | $26.19 (+9.6%) | +0.4 | -0.6c | -0.6 |
| level | BTC | 7 | 4 | $10.32 (+14.4%) |  | -0.5c |  |
| level | ETH | 7 | 2 | -$30.10 (-41.7%) |  | -3.2c |  |
| level | SOL | 8 | 2 | -$40.37 (-49.0%) |  | -4.6c |  |
| level | **all** | 22 | 8 | -$60.15 (-26.6%) | -1.0 | -1.6c | -0.8 |
| lastmin | BTC | 0 | 0 | $0.00 |  |  |  |
| lastmin | ETH | 1 | 0 | -$10.17 (-100.0%) |  |  |  |
| lastmin | SOL | 2 | 0 | -$21.10 (-100.0%) |  |  |  |
| lastmin | **all** | 3 | 0 | -$31.27 (-100.0%) | +0.0 |  |  |

Prices gone half a second later (do not count): catchup 8, level 5, lastmin 1.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 44 checks. Our level 0.0763, catch-up 0.0667, Kalshi 0.0675.
- ETH: 45 checks. Our level 0.1099, catch-up 0.1088, Kalshi 0.1100.
- SOL: 43 checks. Our level 0.0954, catch-up 0.0891, Kalshi 0.0885.

Index check: our copy of the target differed from Kalshi's by 0.0745 hundredths of a percent on average over 12 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
