# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T22:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 260 | 116 | -$386.45 (-14.7%) |  | -1.3c |  |
| catchup | ETH | 259 | 128 | -$86.44 (-3.3%) |  | -0.9c |  |
| catchup | SOL | 259 | 116 | -$334.57 (-12.7%) |  | -1.8c |  |
| catchup | **all** | 778 | 360 | -$807.46 (-10.2%) | -2.6 | -1.3c | -6.1 |
| level | BTC | 243 | 114 | -$173.81 (-7.0%) |  | -2.1c |  |
| level | ETH | 244 | 113 | -$71.99 (-2.9%) |  | -2.0c |  |
| level | SOL | 244 | 91 | -$650.87 (-26.1%) |  | -1.3c |  |
| level | **all** | 731 | 318 | -$896.67 (-12.0%) | -2.3 | -1.9c | -7.2 |
| lastmin | BTC | 40 | 9 | -$216.25 (-52.2%) |  |  |  |
| lastmin | ETH | 34 | 9 | -$95.24 (-27.0%) |  |  |  |
| lastmin | SOL | 34 | 11 | -$77.69 (-22.2%) |  |  |  |
| lastmin | **all** | 108 | 29 | -$389.18 (-34.8%) | -2.6 |  |  |

Prices gone half a second later (do not count): catchup 214, level 210, lastmin 76.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1542 checks. Our level 0.1289, catch-up 0.1277, Kalshi 0.1275.
- ETH: 1510 checks. Our level 0.1249, catch-up 0.1257, Kalshi 0.1256.
- SOL: 1511 checks. Our level 0.1264, catch-up 0.1249, Kalshi 0.1254.

Index check: our copy of the target differed from Kalshi's by 0.0733 hundredths of a percent on average over 774 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
