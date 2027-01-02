# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T05:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 285 | 128 | -$420.14 (-14.5%) |  | -1.2c |  |
| catchup | ETH | 284 | 140 | -$120.78 (-4.2%) |  | -1.0c |  |
| catchup | SOL | 284 | 129 | -$320.60 (-11.1%) |  | -1.6c |  |
| catchup | **all** | 853 | 397 | -$861.52 (-10.0%) | -2.6 | -1.3c | -6.4 |
| level | BTC | 268 | 123 | -$236.67 (-8.7%) |  | -2.1c |  |
| level | ETH | 267 | 121 | -$68.22 (-2.5%) |  | -1.9c |  |
| level | SOL | 268 | 102 | -$455.58 (-16.6%) |  | -1.3c |  |
| level | **all** | 803 | 346 | -$760.47 (-9.3%) | -1.7 | -1.8c | -7.6 |
| lastmin | BTC | 43 | 9 | -$247.69 (-55.6%) |  |  |  |
| lastmin | ETH | 38 | 12 | -$10.76 (-2.7%) |  |  |  |
| lastmin | SOL | 37 | 12 | -$33.21 (-8.7%) |  |  |  |
| lastmin | **all** | 118 | 33 | -$291.66 (-23.9%) | -1.7 |  |  |

Prices gone half a second later (do not count): catchup 241, level 228, lastmin 82.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1694 checks. Our level 0.1311, catch-up 0.1301, Kalshi 0.1298.
- ETH: 1663 checks. Our level 0.1262, catch-up 0.1267, Kalshi 0.1266.
- SOL: 1663 checks. Our level 0.1315, catch-up 0.1308, Kalshi 0.1310.

Index check: our copy of the target differed from Kalshi's by 0.0790 hundredths of a percent on average over 852 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
