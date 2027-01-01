# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T18:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 242 | 106 | -$388.62 (-15.8%) |  | -1.3c |  |
| catchup | ETH | 241 | 118 | -$90.16 (-3.7%) |  | -0.8c |  |
| catchup | SOL | 241 | 107 | -$328.49 (-13.5%) |  | -1.8c |  |
| catchup | **all** | 724 | 331 | -$807.27 (-11.0%) | -2.7 | -1.3c | -5.8 |
| level | BTC | 225 | 103 | -$235.35 (-10.3%) |  | -2.1c |  |
| level | ETH | 227 | 105 | -$35.52 (-1.5%) |  | -1.9c |  |
| level | SOL | 227 | 83 | -$648.62 (-28.0%) |  | -1.4c |  |
| level | **all** | 679 | 291 | -$919.49 (-13.3%) | -2.5 | -1.8c | -6.8 |
| lastmin | BTC | 39 | 9 | -$205.64 (-50.9%) |  |  |  |
| lastmin | ETH | 31 | 7 | -$96.75 (-30.1%) |  |  |  |
| lastmin | SOL | 31 | 11 | -$45.88 (-14.4%) |  |  |  |
| lastmin | **all** | 101 | 27 | -$348.27 (-33.4%) | -2.4 |  |  |

Prices gone half a second later (do not count): catchup 202, level 194, lastmin 70.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1436 checks. Our level 0.1283, catch-up 0.1268, Kalshi 0.1266.
- ETH: 1408 checks. Our level 0.1255, catch-up 0.1265, Kalshi 0.1262.
- SOL: 1408 checks. Our level 0.1254, catch-up 0.1238, Kalshi 0.1242.

Index check: our copy of the target differed from Kalshi's by 0.0737 hundredths of a percent on average over 720 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
