# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T15:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 230 | 102 | -$360.70 (-15.5%) |  | -1.4c |  |
| catchup | ETH | 230 | 112 | -$114.48 (-4.9%) |  | -1.0c |  |
| catchup | SOL | 229 | 103 | -$286.14 (-12.3%) |  | -1.7c |  |
| catchup | **all** | 689 | 317 | -$761.32 (-10.9%) | -2.6 | -1.4c | -5.9 |
| level | BTC | 215 | 101 | -$185.74 (-8.5%) |  | -2.2c |  |
| level | ETH | 217 | 101 | -$53.34 (-2.4%) |  | -2.0c |  |
| level | SOL | 216 | 79 | -$617.93 (-28.0%) |  | -1.5c |  |
| level | **all** | 648 | 281 | -$857.01 (-13.0%) | -2.4 | -2.0c | -7.3 |
| lastmin | BTC | 39 | 9 | -$205.64 (-50.9%) |  |  |  |
| lastmin | ETH | 30 | 7 | -$86.69 (-27.8%) |  |  |  |
| lastmin | SOL | 29 | 11 | -$25.08 (-8.4%) |  |  |  |
| lastmin | **all** | 98 | 27 | -$317.41 (-31.3%) | -2.2 |  |  |

Prices gone half a second later (do not count): catchup 190, level 187, lastmin 68.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1364 checks. Our level 0.1275, catch-up 0.1259, Kalshi 0.1256.
- ETH: 1339 checks. Our level 0.1233, catch-up 0.1243, Kalshi 0.1237.
- SOL: 1339 checks. Our level 0.1255, catch-up 0.1235, Kalshi 0.1239.

Index check: our copy of the target differed from Kalshi's by 0.0733 hundredths of a percent on average over 684 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
