# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T04:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 283 | 127 | -$418.71 (-14.6%) |  | -1.2c |  |
| catchup | ETH | 282 | 139 | -$113.05 (-4.0%) |  | -1.0c |  |
| catchup | SOL | 282 | 128 | -$315.50 (-11.0%) |  | -1.7c |  |
| catchup | **all** | 847 | 394 | -$847.26 (-9.9%) | -2.6 | -1.3c | -6.3 |
| level | BTC | 266 | 122 | -$229.43 (-8.5%) |  | -2.2c |  |
| level | ETH | 266 | 120 | -$81.97 (-3.0%) |  | -1.9c |  |
| level | SOL | 266 | 100 | -$465.79 (-17.1%) |  | -1.3c |  |
| level | **all** | 798 | 342 | -$777.19 (-9.6%) | -1.7 | -1.9c | -7.7 |
| lastmin | BTC | 42 | 9 | -$237.24 (-54.5%) |  |  |  |
| lastmin | ETH | 38 | 12 | -$10.76 (-2.7%) |  |  |  |
| lastmin | SOL | 36 | 12 | -$22.60 (-6.1%) |  |  |  |
| lastmin | **all** | 116 | 33 | -$270.60 (-22.5%) | -1.6 |  |  |

Prices gone half a second later (do not count): catchup 240, level 227, lastmin 81.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1682 checks. Our level 0.1308, catch-up 0.1297, Kalshi 0.1294.
- ETH: 1651 checks. Our level 0.1266, catch-up 0.1272, Kalshi 0.1271.
- SOL: 1651 checks. Our level 0.1315, catch-up 0.1306, Kalshi 0.1309.

Index check: our copy of the target differed from Kalshi's by 0.0783 hundredths of a percent on average over 846 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
