# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T10:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 210 | 94 | -$328.66 (-15.5%) |  | -1.3c |  |
| catchup | ETH | 210 | 106 | -$29.97 (-1.4%) |  | -1.0c |  |
| catchup | SOL | 209 | 96 | -$203.80 (-9.6%) |  | -1.8c |  |
| catchup | **all** | 629 | 296 | -$562.43 (-8.8%) | -2.0 | -1.4c | -5.6 |
| level | BTC | 195 | 93 | -$125.23 (-6.3%) |  | -2.2c |  |
| level | ETH | 198 | 93 | -$26.83 (-1.3%) |  | -1.9c |  |
| level | SOL | 197 | 72 | -$561.35 (-27.9%) |  | -1.4c |  |
| level | **all** | 590 | 258 | -$713.41 (-11.9%) | -2.1 | -1.9c | -7.1 |
| lastmin | BTC | 37 | 9 | -$184.36 (-48.2%) |  |  |  |
| lastmin | ETH | 30 | 7 | -$86.69 (-27.8%) |  |  |  |
| lastmin | SOL | 28 | 11 | -$14.49 (-5.0%) |  |  |  |
| lastmin | **all** | 95 | 27 | -$285.54 (-29.1%) | -2.0 |  |  |

Prices gone half a second later (do not count): catchup 171, level 176, lastmin 66.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1245 checks. Our level 0.1325, catch-up 0.1310, Kalshi 0.1309.
- ETH: 1221 checks. Our level 0.1279, catch-up 0.1290, Kalshi 0.1285.
- SOL: 1223 checks. Our level 0.1262, catch-up 0.1241, Kalshi 0.1243.

Index check: our copy of the target differed from Kalshi's by 0.0758 hundredths of a percent on average over 624 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
