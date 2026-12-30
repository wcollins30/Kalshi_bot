# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T16:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 52 | 23 | -$112.74 (-21.5%) |  | -1.1c |  |
| catchup | ETH | 52 | 22 | -$53.55 (-10.1%) |  | -1.3c |  |
| catchup | SOL | 52 | 26 | -$65.25 (-12.4%) |  | -1.8c |  |
| catchup | **all** | 156 | 71 | -$231.54 (-14.7%) | -1.6 | -1.4c | -3.5 |
| level | BTC | 47 | 23 | -$15.53 (-3.2%) |  | -2.2c |  |
| level | ETH | 48 | 23 | $67.69 (+13.8%) |  | -1.6c |  |
| level | SOL | 48 | 21 | -$84.67 (-17.3%) |  | -2.5c |  |
| level | **all** | 143 | 67 | -$32.51 (-2.2%) | -0.2 | -2.0c | -3.6 |
| lastmin | BTC | 6 | 1 | -$52.13 (-83.9%) |  |  |  |
| lastmin | ETH | 5 | 1 | -$12.07 (-23.2%) |  |  |  |
| lastmin | SOL | 10 | 3 | -$43.59 (-42.1%) |  |  |  |
| lastmin | **all** | 21 | 5 | -$107.79 (-49.5%) | -1.7 |  |  |

Prices gone half a second later (do not count): catchup 42, level 38, lastmin 17.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 304 checks. Our level 0.1169, catch-up 0.1147, Kalshi 0.1157.
- ETH: 298 checks. Our level 0.1560, catch-up 0.1591, Kalshi 0.1578.
- SOL: 296 checks. Our level 0.1005, catch-up 0.0980, Kalshi 0.0999.

Index check: our copy of the target differed from Kalshi's by 0.0710 hundredths of a percent on average over 144 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
