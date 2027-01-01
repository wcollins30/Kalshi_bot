# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T18:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 244 | 107 | -$383.94 (-15.5%) |  | -1.3c |  |
| catchup | ETH | 243 | 118 | -$110.37 (-4.5%) |  | -0.8c |  |
| catchup | SOL | 243 | 108 | -$332.74 (-13.5%) |  | -1.8c |  |
| catchup | **all** | 730 | 333 | -$827.05 (-11.2%) | -2.7 | -1.3c | -5.7 |
| level | BTC | 227 | 104 | -$231.79 (-10.0%) |  | -2.1c |  |
| level | ETH | 229 | 105 | -$55.83 (-2.4%) |  | -1.9c |  |
| level | SOL | 229 | 84 | -$641.26 (-27.4%) |  | -1.3c |  |
| level | **all** | 685 | 293 | -$928.88 (-13.3%) | -2.5 | -1.8c | -6.8 |
| lastmin | BTC | 39 | 9 | -$205.64 (-50.9%) |  |  |  |
| lastmin | ETH | 31 | 7 | -$96.75 (-30.1%) |  |  |  |
| lastmin | SOL | 32 | 11 | -$56.40 (-17.1%) |  |  |  |
| lastmin | **all** | 102 | 27 | -$358.79 (-34.0%) | -2.4 |  |  |

Prices gone half a second later (do not count): catchup 203, level 196, lastmin 71.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1448 checks. Our level 0.1297, catch-up 0.1282, Kalshi 0.1280.
- ETH: 1419 checks. Our level 0.1259, catch-up 0.1267, Kalshi 0.1265.
- SOL: 1420 checks. Our level 0.1262, catch-up 0.1246, Kalshi 0.1250.

Index check: our copy of the target differed from Kalshi's by 0.0738 hundredths of a percent on average over 726 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
