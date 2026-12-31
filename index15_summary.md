# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T03:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 97 | 46 | -$142.56 (-14.5%) |  | -1.6c |  |
| catchup | ETH | 97 | 46 | -$44.46 (-4.5%) |  | -0.4c |  |
| catchup | SOL | 96 | 41 | -$230.21 (-23.7%) |  | -1.9c |  |
| catchup | **all** | 290 | 133 | -$417.23 (-14.2%) | -2.2 | -1.3c | -3.8 |
| level | BTC | 88 | 43 | -$68.03 (-7.6%) |  | -2.7c |  |
| level | ETH | 91 | 39 | -$17.86 (-1.9%) |  | -1.7c |  |
| level | SOL | 87 | 31 | -$291.59 (-32.7%) |  | -1.7c |  |
| level | **all** | 266 | 113 | -$377.48 (-13.9%) | -1.7 | -2.1c | -5.0 |
| lastmin | BTC | 12 | 2 | -$89.22 (-71.3%) |  |  |  |
| lastmin | ETH | 11 | 1 | -$75.24 (-65.3%) |  |  |  |
| lastmin | SOL | 13 | 3 | -$74.86 (-55.5%) |  |  |  |
| lastmin | **all** | 36 | 6 | -$239.32 (-63.8%) | -3.7 |  |  |

Prices gone half a second later (do not count): catchup 90, level 77, lastmin 29.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 572 checks. Our level 0.1287, catch-up 0.1261, Kalshi 0.1260.
- ETH: 561 checks. Our level 0.1395, catch-up 0.1403, Kalshi 0.1395.
- SOL: 560 checks. Our level 0.1099, catch-up 0.1068, Kalshi 0.1077.

Index check: our copy of the target differed from Kalshi's by 0.0757 hundredths of a percent on average over 282 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
