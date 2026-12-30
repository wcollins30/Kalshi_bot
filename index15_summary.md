# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T06:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 14 | 8 | -$2.95 (-2.1%) |  | +0.0c |  |
| catchup | ETH | 15 | 6 | -$28.17 (-18.3%) |  | -1.9c |  |
| catchup | SOL | 15 | 7 | -$27.67 (-18.1%) |  | -1.9c |  |
| catchup | **all** | 44 | 21 | -$58.79 (-13.1%) | -0.7 | -1.3c | -2.0 |
| level | BTC | 13 | 5 | -$24.26 (-18.1%) |  | -1.1c |  |
| level | ETH | 11 | 3 | -$42.86 (-37.6%) |  | -1.8c |  |
| level | SOL | 12 | 3 | -$53.83 (-43.5%) |  | -4.9c |  |
| level | **all** | 36 | 11 | -$120.95 (-32.5%) | -1.5 | -1.8c | -1.5 |
| lastmin | BTC | 1 | 0 | -$10.59 (-100.0%) |  |  |  |
| lastmin | ETH | 1 | 0 | -$10.17 (-100.0%) |  |  |  |
| lastmin | SOL | 3 | 0 | -$31.61 (-100.0%) |  |  |  |
| lastmin | **all** | 5 | 0 | -$52.37 (-100.0%) | +0.0 |  |  |

Prices gone half a second later (do not count): catchup 14, level 6, lastmin 2.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 79 checks. Our level 0.0766, catch-up 0.0714, Kalshi 0.0714.
- ETH: 79 checks. Our level 0.0898, catch-up 0.0897, Kalshi 0.0906.
- SOL: 77 checks. Our level 0.0917, catch-up 0.0888, Kalshi 0.0876.

Index check: our copy of the target differed from Kalshi's by 0.0642 hundredths of a percent on average over 30 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
