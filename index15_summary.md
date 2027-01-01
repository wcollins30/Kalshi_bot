# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T15:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 232 | 102 | -$380.93 (-16.2%) |  | -1.4c |  |
| catchup | ETH | 232 | 113 | -$104.39 (-4.4%) |  | -1.0c |  |
| catchup | SOL | 231 | 105 | -$269.78 (-11.5%) |  | -1.8c |  |
| catchup | **all** | 695 | 320 | -$755.10 (-10.7%) | -2.5 | -1.4c | -6.0 |
| level | BTC | 217 | 102 | -$174.57 (-7.9%) |  | -2.2c |  |
| level | ETH | 219 | 102 | -$31.20 (-1.4%) |  | -2.0c |  |
| level | SOL | 218 | 80 | -$608.70 (-27.4%) |  | -1.5c |  |
| level | **all** | 654 | 284 | -$814.47 (-12.2%) | -2.2 | -2.0c | -7.4 |
| lastmin | BTC | 39 | 9 | -$205.64 (-50.9%) |  |  |  |
| lastmin | ETH | 30 | 7 | -$86.69 (-27.8%) |  |  |  |
| lastmin | SOL | 30 | 11 | -$35.52 (-11.5%) |  |  |  |
| lastmin | **all** | 99 | 27 | -$327.85 (-32.0%) | -2.2 |  |  |

Prices gone half a second later (do not count): catchup 193, level 188, lastmin 68.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1376 checks. Our level 0.1278, catch-up 0.1263, Kalshi 0.1261.
- ETH: 1350 checks. Our level 0.1244, catch-up 0.1255, Kalshi 0.1250.
- SOL: 1351 checks. Our level 0.1271, catch-up 0.1254, Kalshi 0.1258.

Index check: our copy of the target differed from Kalshi's by 0.0736 hundredths of a percent on average over 690 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
