# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T16:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 54 | 25 | -$97.12 (-17.8%) |  | -1.2c |  |
| catchup | ETH | 54 | 22 | -$73.83 (-13.5%) |  | -1.2c |  |
| catchup | SOL | 54 | 26 | -$85.71 (-15.7%) |  | -1.8c |  |
| catchup | **all** | 162 | 73 | -$256.66 (-15.7%) | -1.7 | -1.4c | -3.6 |
| level | BTC | 49 | 24 | -$15.01 (-3.0%) |  | -2.2c |  |
| level | ETH | 50 | 24 | $70.12 (+13.8%) |  | -1.7c |  |
| level | SOL | 49 | 21 | -$94.92 (-18.9%) |  | -2.5c |  |
| level | **all** | 148 | 69 | -$39.81 (-2.6%) | -0.2 | -2.1c | -3.9 |
| lastmin | BTC | 6 | 1 | -$52.13 (-83.9%) |  |  |  |
| lastmin | ETH | 5 | 1 | -$12.07 (-23.2%) |  |  |  |
| lastmin | SOL | 10 | 3 | -$43.59 (-42.1%) |  |  |  |
| lastmin | **all** | 21 | 5 | -$107.79 (-49.5%) | -1.7 |  |  |

Prices gone half a second later (do not count): catchup 45, level 41, lastmin 17.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 316 checks. Our level 0.1208, catch-up 0.1188, Kalshi 0.1193.
- ETH: 310 checks. Our level 0.1562, catch-up 0.1592, Kalshi 0.1577.
- SOL: 308 checks. Our level 0.1064, catch-up 0.1038, Kalshi 0.1056.

Index check: our copy of the target differed from Kalshi's by 0.0743 hundredths of a percent on average over 150 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
