# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T09:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 206 | 92 | -$349.25 (-16.7%) |  | -1.4c |  |
| catchup | ETH | 206 | 105 | -$6.09 (-0.3%) |  | -1.0c |  |
| catchup | SOL | 205 | 93 | -$215.33 (-10.4%) |  | -1.7c |  |
| catchup | **all** | 617 | 290 | -$570.67 (-9.1%) | -2.0 | -1.4c | -5.6 |
| level | BTC | 191 | 90 | -$165.10 (-8.5%) |  | -2.2c |  |
| level | ETH | 194 | 89 | -$56.37 (-2.9%) |  | -2.0c |  |
| level | SOL | 193 | 69 | -$575.06 (-29.2%) |  | -1.3c |  |
| level | **all** | 578 | 248 | -$796.53 (-13.5%) | -2.4 | -1.9c | -7.1 |
| lastmin | BTC | 35 | 8 | -$178.71 (-49.4%) |  |  |  |
| lastmin | ETH | 30 | 7 | -$86.69 (-27.8%) |  |  |  |
| lastmin | SOL | 28 | 11 | -$14.49 (-5.0%) |  |  |  |
| lastmin | **all** | 93 | 26 | -$279.89 (-29.1%) | -1.9 |  |  |

Prices gone half a second later (do not count): catchup 169, level 173, lastmin 66.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1221 checks. Our level 0.1303, catch-up 0.1286, Kalshi 0.1284.
- ETH: 1198 checks. Our level 0.1275, catch-up 0.1282, Kalshi 0.1277.
- SOL: 1199 checks. Our level 0.1273, catch-up 0.1250, Kalshi 0.1251.

Index check: our copy of the target differed from Kalshi's by 0.0767 hundredths of a percent on average over 612 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
