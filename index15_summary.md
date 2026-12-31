# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T12:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 125 | 61 | -$144.31 (-11.4%) |  | -1.8c |  |
| catchup | ETH | 124 | 59 | -$62.83 (-5.0%) |  | -0.8c |  |
| catchup | SOL | 124 | 53 | -$273.94 (-21.8%) |  | -2.2c |  |
| catchup | **all** | 373 | 173 | -$481.08 (-12.7%) | -2.2 | -1.6c | -5.2 |
| level | BTC | 112 | 52 | -$134.58 (-11.8%) |  | -2.7c |  |
| level | ETH | 117 | 50 | -$60.61 (-5.1%) |  | -1.7c |  |
| level | SOL | 114 | 42 | -$345.34 (-29.6%) |  | -1.8c |  |
| level | **all** | 343 | 144 | -$540.53 (-15.4%) | -2.1 | -2.1c | -6.0 |
| lastmin | BTC | 13 | 2 | -$99.74 (-73.5%) |  |  |  |
| lastmin | ETH | 12 | 1 | -$85.66 (-68.2%) |  |  |  |
| lastmin | SOL | 14 | 3 | -$85.53 (-58.8%) |  |  |  |
| lastmin | **all** | 39 | 6 | -$270.93 (-66.6%) | -4.2 |  |  |

Prices gone half a second later (do not count): catchup 117, level 102, lastmin 31.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 736 checks. Our level 0.1226, catch-up 0.1200, Kalshi 0.1199.
- ETH: 725 checks. Our level 0.1318, catch-up 0.1318, Kalshi 0.1315.
- SOL: 720 checks. Our level 0.1153, catch-up 0.1123, Kalshi 0.1128.

Index check: our copy of the target differed from Kalshi's by 0.0726 hundredths of a percent on average over 366 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
