# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T14:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 226 | 100 | -$367.57 (-16.0%) |  | -1.4c |  |
| catchup | ETH | 226 | 112 | -$73.83 (-3.2%) |  | -0.9c |  |
| catchup | SOL | 225 | 103 | -$246.73 (-10.8%) |  | -1.7c |  |
| catchup | **all** | 677 | 315 | -$688.13 (-10.0%) | -2.3 | -1.3c | -5.8 |
| level | BTC | 211 | 99 | -$178.31 (-8.3%) |  | -2.2c |  |
| level | ETH | 213 | 100 | -$29.06 (-1.3%) |  | -2.0c |  |
| level | SOL | 212 | 77 | -$622.02 (-28.7%) |  | -1.4c |  |
| level | **all** | 636 | 276 | -$829.39 (-12.8%) | -2.3 | -1.9c | -7.2 |
| lastmin | BTC | 38 | 9 | -$195.04 (-49.6%) |  |  |  |
| lastmin | ETH | 30 | 7 | -$86.69 (-27.8%) |  |  |  |
| lastmin | SOL | 28 | 11 | -$14.49 (-5.0%) |  |  |  |
| lastmin | **all** | 96 | 27 | -$296.22 (-29.9%) | -2.0 |  |  |

Prices gone half a second later (do not count): catchup 187, level 183, lastmin 66.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1340 checks. Our level 0.1286, catch-up 0.1269, Kalshi 0.1266.
- ETH: 1315 checks. Our level 0.1239, catch-up 0.1250, Kalshi 0.1244.
- SOL: 1315 checks. Our level 0.1244, catch-up 0.1224, Kalshi 0.1227.

Index check: our copy of the target differed from Kalshi's by 0.0734 hundredths of a percent on average over 672 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
