# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T23:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 80 | 38 | -$98.35 (-12.2%) |  | -1.3c |  |
| catchup | ETH | 80 | 39 | -$9.04 (-1.1%) |  | -1.0c |  |
| catchup | SOL | 79 | 37 | -$125.06 (-15.7%) |  | -1.8c |  |
| catchup | **all** | 239 | 114 | -$232.45 (-9.6%) | -1.3 | -1.4c | -3.6 |
| level | BTC | 73 | 38 | -$10.08 (-1.4%) |  | -2.8c |  |
| level | ETH | 75 | 33 | $19.98 (+2.6%) |  | -1.4c |  |
| level | SOL | 72 | 27 | -$216.96 (-29.5%) |  | -1.6c |  |
| level | **all** | 220 | 98 | -$207.06 (-9.2%) | -1.0 | -1.9c | -4.3 |
| lastmin | BTC | 9 | 2 | -$57.57 (-61.5%) |  |  |  |
| lastmin | ETH | 7 | 1 | -$33.14 (-45.3%) |  |  |  |
| lastmin | SOL | 12 | 3 | -$64.32 (-51.7%) |  |  |  |
| lastmin | **all** | 28 | 6 | -$155.03 (-53.3%) | -2.5 |  |  |

Prices gone half a second later (do not count): catchup 71, level 62, lastmin 23.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 467 checks. Our level 0.1329, catch-up 0.1295, Kalshi 0.1300.
- ETH: 459 checks. Our level 0.1499, catch-up 0.1511, Kalshi 0.1497.
- SOL: 454 checks. Our level 0.1115, catch-up 0.1082, Kalshi 0.1095.

Index check: our copy of the target differed from Kalshi's by 0.0764 hundredths of a percent on average over 228 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
