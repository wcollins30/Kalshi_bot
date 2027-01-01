# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T13:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 224 | 99 | -$372.97 (-16.4%) |  | -1.4c |  |
| catchup | ETH | 224 | 111 | -$77.76 (-3.4%) |  | -1.0c |  |
| catchup | SOL | 223 | 102 | -$247.06 (-10.9%) |  | -1.7c |  |
| catchup | **all** | 671 | 312 | -$697.79 (-10.3%) | -2.4 | -1.3c | -5.7 |
| level | BTC | 209 | 99 | -$157.35 (-7.4%) |  | -2.2c |  |
| level | ETH | 211 | 99 | -$31.95 (-1.5%) |  | -2.1c |  |
| level | SOL | 210 | 77 | -$602.01 (-28.1%) |  | -1.4c |  |
| level | **all** | 630 | 275 | -$791.31 (-12.3%) | -2.2 | -1.9c | -7.2 |
| lastmin | BTC | 38 | 9 | -$195.04 (-49.6%) |  |  |  |
| lastmin | ETH | 30 | 7 | -$86.69 (-27.8%) |  |  |  |
| lastmin | SOL | 28 | 11 | -$14.49 (-5.0%) |  |  |  |
| lastmin | **all** | 96 | 27 | -$296.22 (-29.9%) | -2.0 |  |  |

Prices gone half a second later (do not count): catchup 185, level 180, lastmin 66.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1328 checks. Our level 0.1287, catch-up 0.1270, Kalshi 0.1268.
- ETH: 1303 checks. Our level 0.1241, catch-up 0.1251, Kalshi 0.1245.
- SOL: 1304 checks. Our level 0.1245, catch-up 0.1225, Kalshi 0.1228.

Index check: our copy of the target differed from Kalshi's by 0.0737 hundredths of a percent on average over 666 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
