# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T17:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 240 | 105 | -$407.87 (-16.8%) |  | -1.3c |  |
| catchup | ETH | 239 | 117 | -$97.02 (-4.0%) |  | -0.8c |  |
| catchup | SOL | 239 | 107 | -$307.98 (-12.7%) |  | -1.7c |  |
| catchup | **all** | 718 | 329 | -$812.87 (-11.2%) | -2.7 | -1.3c | -5.7 |
| level | BTC | 223 | 103 | -$215.07 (-9.5%) |  | -2.1c |  |
| level | ETH | 225 | 104 | -$38.37 (-1.7%) |  | -1.8c |  |
| level | SOL | 225 | 83 | -$628.14 (-27.4%) |  | -1.3c |  |
| level | **all** | 673 | 290 | -$881.58 (-12.9%) | -2.4 | -1.8c | -6.7 |
| lastmin | BTC | 39 | 9 | -$205.64 (-50.9%) |  |  |  |
| lastmin | ETH | 31 | 7 | -$96.75 (-30.1%) |  |  |  |
| lastmin | SOL | 30 | 11 | -$35.52 (-11.5%) |  |  |  |
| lastmin | **all** | 100 | 27 | -$337.91 (-32.7%) | -2.3 |  |  |

Prices gone half a second later (do not count): catchup 200, level 194, lastmin 70.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1424 checks. Our level 0.1276, catch-up 0.1261, Kalshi 0.1258.
- ETH: 1396 checks. Our level 0.1253, catch-up 0.1265, Kalshi 0.1261.
- SOL: 1396 checks. Our level 0.1259, catch-up 0.1243, Kalshi 0.1248.

Index check: our copy of the target differed from Kalshi's by 0.0740 hundredths of a percent on average over 714 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
