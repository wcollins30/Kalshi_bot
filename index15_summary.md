# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T06:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 291 | 131 | -$401.62 (-13.6%) |  | -1.2c |  |
| catchup | ETH | 290 | 143 | -$86.89 (-3.0%) |  | -1.1c |  |
| catchup | SOL | 290 | 132 | -$291.62 (-9.9%) |  | -1.6c |  |
| catchup | **all** | 871 | 406 | -$780.13 (-8.8%) | -2.3 | -1.3c | -6.5 |
| level | BTC | 274 | 125 | -$262.79 (-9.4%) |  | -2.1c |  |
| level | ETH | 273 | 123 | -$41.67 (-1.5%) |  | -1.9c |  |
| level | SOL | 274 | 105 | -$449.84 (-16.1%) |  | -1.4c |  |
| level | **all** | 821 | 353 | -$754.30 (-9.0%) | -1.7 | -1.8c | -7.8 |
| lastmin | BTC | 45 | 10 | -$231.64 (-49.6%) |  |  |  |
| lastmin | ETH | 38 | 12 | -$10.76 (-2.7%) |  |  |  |
| lastmin | SOL | 38 | 12 | -$43.75 (-11.1%) |  |  |  |
| lastmin | **all** | 121 | 34 | -$286.15 (-22.8%) | -1.6 |  |  |

Prices gone half a second later (do not count): catchup 249, level 237, lastmin 84.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1729 checks. Our level 0.1325, catch-up 0.1315, Kalshi 0.1312.
- ETH: 1698 checks. Our level 0.1260, catch-up 0.1264, Kalshi 0.1263.
- SOL: 1698 checks. Our level 0.1331, catch-up 0.1329, Kalshi 0.1330.

Index check: our copy of the target differed from Kalshi's by 0.0801 hundredths of a percent on average over 870 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
