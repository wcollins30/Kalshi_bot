# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T05:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 105 | 53 | -$104.59 (-9.9%) |  | -1.8c |  |
| catchup | ETH | 105 | 51 | -$50.72 (-4.8%) |  | -0.5c |  |
| catchup | SOL | 104 | 46 | -$224.91 (-21.4%) |  | -2.2c |  |
| catchup | **all** | 314 | 150 | -$380.22 (-12.0%) | -2.0 | -1.5c | -4.4 |
| level | BTC | 95 | 47 | -$70.31 (-7.3%) |  | -2.7c |  |
| level | ETH | 99 | 43 | -$41.99 (-4.2%) |  | -1.6c |  |
| level | SOL | 95 | 34 | -$314.39 (-32.3%) |  | -1.7c |  |
| level | **all** | 289 | 124 | -$426.69 (-14.5%) | -1.8 | -2.0c | -5.2 |
| lastmin | BTC | 12 | 2 | -$89.22 (-71.3%) |  |  |  |
| lastmin | ETH | 11 | 1 | -$75.24 (-65.3%) |  |  |  |
| lastmin | SOL | 14 | 3 | -$85.53 (-58.8%) |  |  |  |
| lastmin | **all** | 37 | 6 | -$249.99 (-64.8%) | -3.8 |  |  |

Prices gone half a second later (do not count): catchup 97, level 84, lastmin 29.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 619 checks. Our level 0.1262, catch-up 0.1236, Kalshi 0.1237.
- ETH: 608 checks. Our level 0.1354, catch-up 0.1360, Kalshi 0.1354.
- SOL: 606 checks. Our level 0.1142, catch-up 0.1109, Kalshi 0.1119.

Index check: our copy of the target differed from Kalshi's by 0.0753 hundredths of a percent on average over 306 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
