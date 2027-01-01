# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T16:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 236 | 104 | -$381.81 (-16.0%) |  | -1.5c |  |
| catchup | ETH | 236 | 115 | -$93.65 (-3.9%) |  | -0.8c |  |
| catchup | SOL | 235 | 106 | -$284.42 (-12.0%) |  | -1.7c |  |
| catchup | **all** | 707 | 325 | -$759.88 (-10.6%) | -2.5 | -1.3c | -5.9 |
| level | BTC | 221 | 103 | -$194.17 (-8.6%) |  | -2.2c |  |
| level | ETH | 223 | 104 | -$17.51 (-0.8%) |  | -2.0c |  |
| level | SOL | 221 | 82 | -$601.01 (-26.7%) |  | -1.4c |  |
| level | **all** | 665 | 289 | -$812.69 (-12.0%) | -2.2 | -1.9c | -7.2 |
| lastmin | BTC | 39 | 9 | -$205.64 (-50.9%) |  |  |  |
| lastmin | ETH | 31 | 7 | -$96.75 (-30.1%) |  |  |  |
| lastmin | SOL | 30 | 11 | -$35.52 (-11.5%) |  |  |  |
| lastmin | **all** | 100 | 27 | -$337.91 (-32.7%) | -2.3 |  |  |

Prices gone half a second later (do not count): catchup 196, level 192, lastmin 70.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1400 checks. Our level 0.1291, catch-up 0.1277, Kalshi 0.1274.
- ETH: 1374 checks. Our level 0.1268, catch-up 0.1282, Kalshi 0.1278.
- SOL: 1374 checks. Our level 0.1275, catch-up 0.1260, Kalshi 0.1265.

Index check: our copy of the target differed from Kalshi's by 0.0733 hundredths of a percent on average over 702 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
