# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T07:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 293 | 133 | -$392.62 (-13.2%) |  | -1.2c |  |
| catchup | ETH | 292 | 145 | -$74.53 (-2.5%) |  | -1.0c |  |
| catchup | SOL | 292 | 134 | -$276.47 (-9.3%) |  | -1.6c |  |
| catchup | **all** | 877 | 412 | -$743.62 (-8.4%) | -2.2 | -1.3c | -6.4 |
| level | BTC | 276 | 126 | -$269.17 (-9.6%) |  | -2.1c |  |
| level | ETH | 274 | 123 | -$51.92 (-1.9%) |  | -2.0c |  |
| level | SOL | 276 | 106 | -$443.51 (-15.7%) |  | -1.4c |  |
| level | **all** | 826 | 355 | -$764.60 (-9.1%) | -1.7 | -1.9c | -7.9 |
| lastmin | BTC | 45 | 10 | -$231.64 (-49.6%) |  |  |  |
| lastmin | ETH | 38 | 12 | -$10.76 (-2.7%) |  |  |  |
| lastmin | SOL | 39 | 12 | -$54.24 (-13.5%) |  |  |  |
| lastmin | **all** | 122 | 34 | -$296.64 (-23.5%) | -1.7 |  |  |

Prices gone half a second later (do not count): catchup 249, level 238, lastmin 84.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1741 checks. Our level 0.1320, catch-up 0.1310, Kalshi 0.1306.
- ETH: 1710 checks. Our level 0.1255, catch-up 0.1258, Kalshi 0.1257.
- SOL: 1710 checks. Our level 0.1334, catch-up 0.1332, Kalshi 0.1333.

Index check: our copy of the target differed from Kalshi's by 0.0805 hundredths of a percent on average over 876 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
