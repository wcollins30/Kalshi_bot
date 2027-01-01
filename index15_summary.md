# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T11:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 216 | 97 | -$329.00 (-15.0%) |  | -1.4c |  |
| catchup | ETH | 216 | 110 | -$10.76 (-0.5%) |  | -0.9c |  |
| catchup | SOL | 215 | 99 | -$214.95 (-9.9%) |  | -1.7c |  |
| catchup | **all** | 647 | 306 | -$554.71 (-8.5%) | -1.9 | -1.3c | -5.7 |
| level | BTC | 201 | 97 | -$108.42 (-5.3%) |  | -2.1c |  |
| level | ETH | 204 | 95 | -$48.50 (-2.3%) |  | -2.0c |  |
| level | SOL | 203 | 74 | -$586.32 (-28.3%) |  | -1.4c |  |
| level | **all** | 608 | 266 | -$743.24 (-12.0%) | -2.1 | -1.9c | -7.3 |
| lastmin | BTC | 37 | 9 | -$184.36 (-48.2%) |  |  |  |
| lastmin | ETH | 30 | 7 | -$86.69 (-27.8%) |  |  |  |
| lastmin | SOL | 28 | 11 | -$14.49 (-5.0%) |  |  |  |
| lastmin | **all** | 95 | 27 | -$285.54 (-29.1%) | -2.0 |  |  |

Prices gone half a second later (do not count): catchup 176, level 179, lastmin 66.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1281 checks. Our level 0.1310, catch-up 0.1295, Kalshi 0.1293.
- ETH: 1257 checks. Our level 0.1269, catch-up 0.1279, Kalshi 0.1274.
- SOL: 1257 checks. Our level 0.1269, catch-up 0.1249, Kalshi 0.1251.

Index check: our copy of the target differed from Kalshi's by 0.0750 hundredths of a percent on average over 642 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
