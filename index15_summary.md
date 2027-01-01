# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T05:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 192 | 86 | -$327.38 (-16.8%) |  | -1.4c |  |
| catchup | ETH | 192 | 99 | $44.07 (+2.3%) |  | -0.8c |  |
| catchup | SOL | 191 | 90 | -$143.88 (-7.4%) |  | -1.8c |  |
| catchup | **all** | 575 | 275 | -$427.19 (-7.3%) | -1.6 | -1.3c | -5.4 |
| level | BTC | 177 | 83 | -$166.60 (-9.3%) |  | -2.4c |  |
| level | ETH | 180 | 83 | -$17.49 (-1.0%) |  | -2.0c |  |
| level | SOL | 179 | 65 | -$500.96 (-27.4%) |  | -1.3c |  |
| level | **all** | 536 | 231 | -$685.05 (-12.5%) | -2.1 | -1.9c | -7.0 |
| lastmin | BTC | 32 | 8 | -$147.56 (-44.6%) |  |  |  |
| lastmin | ETH | 26 | 6 | -$56.21 (-20.8%) |  |  |  |
| lastmin | SOL | 26 | 9 | -$39.36 (-14.7%) |  |  |  |
| lastmin | **all** | 84 | 23 | -$243.13 (-28.0%) | -1.7 |  |  |

Prices gone half a second later (do not count): catchup 158, level 163, lastmin 59.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1137 checks. Our level 0.1287, catch-up 0.1265, Kalshi 0.1264.
- ETH: 1115 checks. Our level 0.1304, catch-up 0.1311, Kalshi 0.1306.
- SOL: 1115 checks. Our level 0.1273, catch-up 0.1250, Kalshi 0.1252.

Index check: our copy of the target differed from Kalshi's by 0.0799 hundredths of a percent on average over 570 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
