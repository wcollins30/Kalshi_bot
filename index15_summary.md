# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T08:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 114 | 56 | -$140.78 (-12.2%) |  | -1.7c |  |
| catchup | ETH | 113 | 55 | -$41.12 (-3.6%) |  | -0.7c |  |
| catchup | SOL | 113 | 48 | -$280.07 (-24.5%) |  | -2.3c |  |
| catchup | **all** | 340 | 159 | -$461.97 (-13.4%) | -2.3 | -1.5c | -4.8 |
| level | BTC | 101 | 49 | -$91.21 (-8.9%) |  | -2.8c |  |
| level | ETH | 107 | 46 | -$42.60 (-3.9%) |  | -1.6c |  |
| level | SOL | 104 | 37 | -$356.04 (-33.4%) |  | -1.5c |  |
| level | **all** | 312 | 132 | -$489.85 (-15.4%) | -2.1 | -2.0c | -5.3 |
| lastmin | BTC | 13 | 2 | -$99.74 (-73.5%) |  |  |  |
| lastmin | ETH | 11 | 1 | -$75.24 (-65.3%) |  |  |  |
| lastmin | SOL | 14 | 3 | -$85.53 (-58.8%) |  |  |  |
| lastmin | **all** | 38 | 6 | -$260.51 (-65.7%) | -4.0 |  |  |

Prices gone half a second later (do not count): catchup 109, level 91, lastmin 30.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 671 checks. Our level 0.1239, catch-up 0.1217, Kalshi 0.1217.
- ETH: 660 checks. Our level 0.1321, catch-up 0.1326, Kalshi 0.1322.
- SOL: 658 checks. Our level 0.1120, catch-up 0.1089, Kalshi 0.1095.

Index check: our copy of the target differed from Kalshi's by 0.0759 hundredths of a percent on average over 333 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
