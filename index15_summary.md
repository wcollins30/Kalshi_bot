# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T16:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 234 | 104 | -$361.81 (-15.3%) |  | -1.4c |  |
| catchup | ETH | 234 | 114 | -$90.06 (-3.8%) |  | -0.9c |  |
| catchup | SOL | 233 | 106 | -$264.24 (-11.2%) |  | -1.8c |  |
| catchup | **all** | 701 | 324 | -$716.11 (-10.1%) | -2.4 | -1.4c | -6.0 |
| level | BTC | 219 | 102 | -$195.37 (-8.8%) |  | -2.3c |  |
| level | ETH | 221 | 103 | -$16.87 (-0.7%) |  | -2.0c |  |
| level | SOL | 220 | 81 | -$608.97 (-27.1%) |  | -1.4c |  |
| level | **all** | 660 | 286 | -$821.21 (-12.2%) | -2.2 | -2.0c | -7.4 |
| lastmin | BTC | 39 | 9 | -$205.64 (-50.9%) |  |  |  |
| lastmin | ETH | 31 | 7 | -$96.75 (-30.1%) |  |  |  |
| lastmin | SOL | 30 | 11 | -$35.52 (-11.5%) |  |  |  |
| lastmin | **all** | 100 | 27 | -$337.91 (-32.7%) | -2.3 |  |  |

Prices gone half a second later (do not count): catchup 195, level 190, lastmin 69.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1388 checks. Our level 0.1283, catch-up 0.1268, Kalshi 0.1265.
- ETH: 1362 checks. Our level 0.1264, catch-up 0.1277, Kalshi 0.1273.
- SOL: 1363 checks. Our level 0.1281, catch-up 0.1265, Kalshi 0.1270.

Index check: our copy of the target differed from Kalshi's by 0.0733 hundredths of a percent on average over 696 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
