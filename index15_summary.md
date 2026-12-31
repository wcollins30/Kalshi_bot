# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T06:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 109 | 55 | -$102.50 (-9.3%) |  | -1.8c |  |
| catchup | ETH | 109 | 53 | -$39.57 (-3.6%) |  | -0.6c |  |
| catchup | SOL | 108 | 47 | -$246.20 (-22.5%) |  | -2.4c |  |
| catchup | **all** | 326 | 155 | -$388.27 (-11.8%) | -2.0 | -1.6c | -4.8 |
| level | BTC | 98 | 47 | -$100.95 (-10.1%) |  | -2.7c |  |
| level | ETH | 103 | 44 | -$44.49 (-4.2%) |  | -1.5c |  |
| level | SOL | 99 | 35 | -$336.58 (-33.2%) |  | -1.8c |  |
| level | **all** | 300 | 126 | -$482.02 (-15.8%) | -2.0 | -2.0c | -5.3 |
| lastmin | BTC | 12 | 2 | -$89.22 (-71.3%) |  |  |  |
| lastmin | ETH | 11 | 1 | -$75.24 (-65.3%) |  |  |  |
| lastmin | SOL | 14 | 3 | -$85.53 (-58.8%) |  |  |  |
| lastmin | **all** | 37 | 6 | -$249.99 (-64.8%) | -3.8 |  |  |

Prices gone half a second later (do not count): catchup 102, level 89, lastmin 29.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 642 checks. Our level 0.1256, catch-up 0.1229, Kalshi 0.1229.
- ETH: 631 checks. Our level 0.1335, catch-up 0.1340, Kalshi 0.1335.
- SOL: 630 checks. Our level 0.1154, catch-up 0.1124, Kalshi 0.1130.

Index check: our copy of the target differed from Kalshi's by 0.0739 hundredths of a percent on average over 318 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
