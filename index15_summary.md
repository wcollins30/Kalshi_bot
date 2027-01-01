# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T14:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 228 | 101 | -$359.24 (-15.5%) |  | -1.5c |  |
| catchup | ETH | 228 | 112 | -$94.24 (-4.1%) |  | -1.0c |  |
| catchup | SOL | 227 | 103 | -$265.95 (-11.6%) |  | -1.7c |  |
| catchup | **all** | 683 | 316 | -$719.43 (-10.4%) | -2.4 | -1.4c | -5.9 |
| level | BTC | 213 | 100 | -$183.19 (-8.5%) |  | -2.1c |  |
| level | ETH | 215 | 101 | -$33.14 (-1.5%) |  | -2.0c |  |
| level | SOL | 214 | 77 | -$641.54 (-29.4%) |  | -1.4c |  |
| level | **all** | 642 | 278 | -$857.87 (-13.1%) | -2.4 | -1.9c | -7.1 |
| lastmin | BTC | 38 | 9 | -$195.04 (-49.6%) |  |  |  |
| lastmin | ETH | 30 | 7 | -$86.69 (-27.8%) |  |  |  |
| lastmin | SOL | 28 | 11 | -$14.49 (-5.0%) |  |  |  |
| lastmin | **all** | 96 | 27 | -$296.22 (-29.9%) | -2.0 |  |  |

Prices gone half a second later (do not count): catchup 189, level 186, lastmin 66.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1352 checks. Our level 0.1279, catch-up 0.1263, Kalshi 0.1260.
- ETH: 1327 checks. Our level 0.1239, catch-up 0.1250, Kalshi 0.1243.
- SOL: 1327 checks. Our level 0.1254, catch-up 0.1232, Kalshi 0.1236.

Index check: our copy of the target differed from Kalshi's by 0.0734 hundredths of a percent on average over 678 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
