# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T00:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 172 | 81 | -$218.36 (-12.5%) |  | -1.5c |  |
| catchup | ETH | 172 | 88 | $0.40 (+0.0%) |  | -1.0c |  |
| catchup | SOL | 171 | 79 | -$199.65 (-11.5%) |  | -1.8c |  |
| catchup | **all** | 515 | 248 | -$417.61 (-8.0%) | -1.6 | -1.4c | -5.5 |
| level | BTC | 157 | 73 | -$155.94 (-9.8%) |  | -2.6c |  |
| level | ETH | 160 | 74 | $0.81 (+0.0%) |  | -1.9c |  |
| level | SOL | 159 | 58 | -$433.52 (-26.6%) |  | -1.4c |  |
| level | **all** | 476 | 205 | -$588.65 (-12.1%) | -1.9 | -2.0c | -6.9 |
| lastmin | BTC | 23 | 5 | -$109.38 (-45.7%) |  |  |  |
| lastmin | ETH | 23 | 6 | -$25.01 (-10.5%) |  |  |  |
| lastmin | SOL | 24 | 9 | -$18.82 (-7.6%) |  |  |  |
| lastmin | **all** | 70 | 20 | -$153.21 (-21.1%) | -1.1 |  |  |

Prices gone half a second later (do not count): catchup 144, level 145, lastmin 48.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1017 checks. Our level 0.1256, catch-up 0.1233, Kalshi 0.1232.
- ETH: 999 checks. Our level 0.1291, catch-up 0.1297, Kalshi 0.1292.
- SOL: 998 checks. Our level 0.1221, catch-up 0.1195, Kalshi 0.1198.

Index check: our copy of the target differed from Kalshi's by 0.0825 hundredths of a percent on average over 510 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
