# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T20:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 252 | 111 | -$402.63 (-15.8%) |  | -1.3c |  |
| catchup | ETH | 251 | 124 | -$98.81 (-3.9%) |  | -0.8c |  |
| catchup | SOL | 251 | 113 | -$310.19 (-12.2%) |  | -1.8c |  |
| catchup | **all** | 754 | 348 | -$811.63 (-10.6%) | -2.6 | -1.3c | -5.8 |
| level | BTC | 235 | 109 | -$196.18 (-8.2%) |  | -2.2c |  |
| level | ETH | 236 | 111 | -$29.65 (-1.2%) |  | -1.8c |  |
| level | SOL | 237 | 88 | -$645.94 (-26.7%) |  | -1.3c |  |
| level | **all** | 708 | 308 | -$871.77 (-12.1%) | -2.3 | -1.8c | -7.0 |
| lastmin | BTC | 39 | 9 | -$205.64 (-50.9%) |  |  |  |
| lastmin | ETH | 33 | 9 | -$84.71 (-24.8%) |  |  |  |
| lastmin | SOL | 33 | 11 | -$67.06 (-19.7%) |  |  |  |
| lastmin | **all** | 105 | 29 | -$357.41 (-32.9%) | -2.4 |  |  |

Prices gone half a second later (do not count): catchup 210, level 204, lastmin 74.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1496 checks. Our level 0.1289, catch-up 0.1275, Kalshi 0.1273.
- ETH: 1465 checks. Our level 0.1240, catch-up 0.1248, Kalshi 0.1246.
- SOL: 1465 checks. Our level 0.1258, catch-up 0.1242, Kalshi 0.1247.

Index check: our copy of the target differed from Kalshi's by 0.0738 hundredths of a percent on average over 750 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
