# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T08:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 22 | 10 | -$49.97 (-22.5%) |  | +0.0c |  |
| catchup | ETH | 23 | 10 | -$29.79 (-12.7%) |  | -0.8c |  |
| catchup | SOL | 23 | 11 | -$42.64 (-18.3%) |  | -1.3c |  |
| catchup | **all** | 68 | 31 | -$122.40 (-17.8%) | -1.3 | -0.7c | -1.3 |
| level | BTC | 19 | 8 | -$31.65 (-16.3%) |  | -1.5c |  |
| level | ETH | 18 | 6 | -$58.92 (-32.0%) |  | -0.7c |  |
| level | SOL | 19 | 7 | -$63.31 (-32.6%) |  | -3.7c |  |
| level | **all** | 56 | 21 | -$153.88 (-26.9%) | -1.7 | -1.5c | -1.9 |
| lastmin | BTC | 2 | 1 | -$9.83 (-49.6%) |  |  |  |
| lastmin | ETH | 3 | 1 | $8.67 (+27.7%) |  |  |  |
| lastmin | SOL | 3 | 0 | -$31.61 (-100.0%) |  |  |  |
| lastmin | **all** | 8 | 2 | -$32.77 (-39.6%) | -0.8 |  |  |

Prices gone half a second later (do not count): catchup 21, level 9, lastmin 4.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 127 checks. Our level 0.0760, catch-up 0.0735, Kalshi 0.0726.
- ETH: 125 checks. Our level 0.0890, catch-up 0.0886, Kalshi 0.0896.
- SOL: 122 checks. Our level 0.0895, catch-up 0.0852, Kalshi 0.0847.

Index check: our copy of the target differed from Kalshi's by 0.0727 hundredths of a percent on average over 54 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
