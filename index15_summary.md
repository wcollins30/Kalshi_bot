# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T06:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 107 | 54 | -$100.98 (-9.3%) |  | -1.9c |  |
| catchup | ETH | 107 | 52 | -$40.27 (-3.7%) |  | -0.6c |  |
| catchup | SOL | 106 | 46 | -$244.95 (-22.9%) |  | -2.2c |  |
| catchup | **all** | 320 | 152 | -$386.20 (-11.9%) | -1.9 | -1.6c | -4.7 |
| level | BTC | 97 | 47 | -$90.44 (-9.2%) |  | -2.7c |  |
| level | ETH | 101 | 44 | -$24.26 (-2.4%) |  | -1.6c |  |
| level | SOL | 97 | 34 | -$335.14 (-33.7%) |  | -1.6c |  |
| level | **all** | 295 | 125 | -$449.84 (-15.0%) | -1.9 | -2.0c | -5.3 |
| lastmin | BTC | 12 | 2 | -$89.22 (-71.3%) |  |  |  |
| lastmin | ETH | 11 | 1 | -$75.24 (-65.3%) |  |  |  |
| lastmin | SOL | 14 | 3 | -$85.53 (-58.8%) |  |  |  |
| lastmin | **all** | 37 | 6 | -$249.99 (-64.8%) | -3.8 |  |  |

Prices gone half a second later (do not count): catchup 100, level 87, lastmin 29.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 631 checks. Our level 0.1274, catch-up 0.1246, Kalshi 0.1246.
- ETH: 619 checks. Our level 0.1354, catch-up 0.1361, Kalshi 0.1355.
- SOL: 618 checks. Our level 0.1139, catch-up 0.1106, Kalshi 0.1115.

Index check: our copy of the target differed from Kalshi's by 0.0746 hundredths of a percent on average over 312 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
