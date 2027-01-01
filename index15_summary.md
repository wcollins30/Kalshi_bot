# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T19:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 248 | 108 | -$405.77 (-16.1%) |  | -1.3c |  |
| catchup | ETH | 247 | 121 | -$101.33 (-4.0%) |  | -0.8c |  |
| catchup | SOL | 247 | 110 | -$337.15 (-13.5%) |  | -1.8c |  |
| catchup | **all** | 742 | 339 | -$844.25 (-11.2%) | -2.8 | -1.3c | -5.8 |
| level | BTC | 231 | 106 | -$240.21 (-10.2%) |  | -2.1c |  |
| level | ETH | 233 | 108 | -$40.78 (-1.7%) |  | -1.8c |  |
| level | SOL | 233 | 86 | -$645.95 (-27.2%) |  | -1.3c |  |
| level | **all** | 697 | 300 | -$926.94 (-13.1%) | -2.5 | -1.8c | -6.8 |
| lastmin | BTC | 39 | 9 | -$205.64 (-50.9%) |  |  |  |
| lastmin | ETH | 32 | 8 | -$87.78 (-26.5%) |  |  |  |
| lastmin | SOL | 33 | 11 | -$67.06 (-19.7%) |  |  |  |
| lastmin | **all** | 104 | 28 | -$360.48 (-33.5%) | -2.4 |  |  |

Prices gone half a second later (do not count): catchup 207, level 198, lastmin 73.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1472 checks. Our level 0.1291, catch-up 0.1276, Kalshi 0.1274.
- ETH: 1442 checks. Our level 0.1256, catch-up 0.1264, Kalshi 0.1262.
- SOL: 1443 checks. Our level 0.1260, catch-up 0.1244, Kalshi 0.1249.

Index check: our copy of the target differed from Kalshi's by 0.0740 hundredths of a percent on average over 738 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
