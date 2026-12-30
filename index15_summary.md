# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T19:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 64 | 29 | -$118.62 (-18.3%) |  | -1.3c |  |
| catchup | ETH | 64 | 28 | -$76.73 (-11.8%) |  | -1.1c |  |
| catchup | SOL | 63 | 29 | -$136.09 (-21.4%) |  | -1.5c |  |
| catchup | **all** | 191 | 86 | -$331.44 (-17.2%) | -2.1 | -1.3c | -3.7 |
| level | BTC | 57 | 31 | $30.66 (+5.3%) |  | -2.7c |  |
| level | ETH | 60 | 28 | $54.34 (+8.9%) |  | -1.1c |  |
| level | SOL | 58 | 24 | -$137.17 (-23.1%) |  | -1.9c |  |
| level | **all** | 175 | 83 | -$52.17 (-2.9%) | -0.3 | -1.9c | -3.9 |
| lastmin | BTC | 8 | 1 | -$73.26 (-88.0%) |  |  |  |
| lastmin | ETH | 5 | 1 | -$12.07 (-23.2%) |  |  |  |
| lastmin | SOL | 10 | 3 | -$43.59 (-42.1%) |  |  |  |
| lastmin | **all** | 23 | 5 | -$128.92 (-54.0%) | -2.1 |  |  |

Prices gone half a second later (do not count): catchup 59, level 52, lastmin 20.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 375 checks. Our level 0.1210, catch-up 0.1192, Kalshi 0.1198.
- ETH: 367 checks. Our level 0.1432, catch-up 0.1455, Kalshi 0.1438.
- SOL: 364 checks. Our level 0.1000, catch-up 0.0977, Kalshi 0.0989.

Index check: our copy of the target differed from Kalshi's by 0.0747 hundredths of a percent on average over 180 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
