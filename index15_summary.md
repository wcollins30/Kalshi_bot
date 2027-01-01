# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T12:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 218 | 97 | -$349.33 (-15.8%) |  | -1.4c |  |
| catchup | ETH | 218 | 110 | -$31.24 (-1.4%) |  | -0.9c |  |
| catchup | SOL | 217 | 99 | -$235.29 (-10.7%) |  | -1.7c |  |
| catchup | **all** | 653 | 306 | -$615.86 (-9.3%) | -2.1 | -1.3c | -5.7 |
| level | BTC | 203 | 97 | -$129.30 (-6.3%) |  | -2.1c |  |
| level | ETH | 205 | 96 | -$19.03 (-0.9%) |  | -2.0c |  |
| level | SOL | 205 | 74 | -$606.97 (-29.0%) |  | -1.4c |  |
| level | **all** | 613 | 267 | -$755.30 (-12.1%) | -2.2 | -1.9c | -7.4 |
| lastmin | BTC | 37 | 9 | -$184.36 (-48.2%) |  |  |  |
| lastmin | ETH | 30 | 7 | -$86.69 (-27.8%) |  |  |  |
| lastmin | SOL | 28 | 11 | -$14.49 (-5.0%) |  |  |  |
| lastmin | **all** | 95 | 27 | -$285.54 (-29.1%) | -2.0 |  |  |

Prices gone half a second later (do not count): catchup 179, level 180, lastmin 66.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1293 checks. Our level 0.1303, catch-up 0.1288, Kalshi 0.1286.
- ETH: 1269 checks. Our level 0.1265, catch-up 0.1275, Kalshi 0.1269.
- SOL: 1269 checks. Our level 0.1264, catch-up 0.1243, Kalshi 0.1246.

Index check: our copy of the target differed from Kalshi's by 0.0745 hundredths of a percent on average over 648 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
