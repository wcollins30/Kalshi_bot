# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T05:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 10 | 7 | $24.22 (+24.0%) |  | -0.1c |  |
| catchup | ETH | 11 | 4 | -$24.11 (-21.3%) |  | -1.2c |  |
| catchup | SOL | 11 | 5 | -$26.63 (-23.9%) |  | -1.2c |  |
| catchup | **all** | 32 | 16 | -$26.52 (-8.1%) | -0.3 | -0.9c | -1.0 |
| level | BTC | 9 | 4 | -$10.89 (-11.7%) |  | -0.8c |  |
| level | ETH | 7 | 2 | -$30.10 (-41.7%) |  | -3.2c |  |
| level | SOL | 8 | 2 | -$40.37 (-49.0%) |  | -4.6c |  |
| level | **all** | 24 | 8 | -$81.36 (-32.9%) | -1.3 | -1.6c | -1.0 |
| lastmin | BTC | 0 | 0 | $0.00 |  |  |  |
| lastmin | ETH | 1 | 0 | -$10.17 (-100.0%) |  |  |  |
| lastmin | SOL | 2 | 0 | -$21.10 (-100.0%) |  |  |  |
| lastmin | **all** | 3 | 0 | -$31.27 (-100.0%) | +0.0 |  |  |

Prices gone half a second later (do not count): catchup 10, level 6, lastmin 1.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 55 checks. Our level 0.0618, catch-up 0.0538, Kalshi 0.0545.
- ETH: 55 checks. Our level 0.0905, catch-up 0.0895, Kalshi 0.0905.
- SOL: 53 checks. Our level 0.0780, catch-up 0.0731, Kalshi 0.0724.

Index check: our copy of the target differed from Kalshi's by 0.0663 hundredths of a percent on average over 18 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
