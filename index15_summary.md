# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T19:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 152 | 72 | -$188.84 (-12.3%) |  | -1.7c |  |
| catchup | ETH | 152 | 78 | $25.14 (+1.6%) |  | -0.9c |  |
| catchup | SOL | 151 | 68 | -$230.45 (-15.1%) |  | -1.9c |  |
| catchup | **all** | 455 | 218 | -$394.15 (-8.6%) | -1.6 | -1.5c | -5.0 |
| level | BTC | 138 | 61 | -$201.18 (-14.3%) |  | -2.6c |  |
| level | ETH | 143 | 63 | -$42.53 (-2.9%) |  | -1.7c |  |
| level | SOL | 139 | 51 | -$400.66 (-28.1%) |  | -1.6c |  |
| level | **all** | 420 | 175 | -$644.37 (-15.0%) | -2.2 | -2.0c | -6.5 |
| lastmin | BTC | 19 | 3 | -$140.63 (-70.8%) |  |  |  |
| lastmin | ETH | 19 | 4 | -$51.95 (-26.2%) |  |  |  |
| lastmin | SOL | 21 | 7 | -$43.63 (-20.1%) |  |  |  |
| lastmin | **all** | 59 | 14 | -$236.21 (-38.5%) | -2.1 |  |  |

Prices gone half a second later (do not count): catchup 135, level 129, lastmin 39.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 901 checks. Our level 0.1219, catch-up 0.1197, Kalshi 0.1194.
- ETH: 885 checks. Our level 0.1306, catch-up 0.1306, Kalshi 0.1304.
- SOL: 882 checks. Our level 0.1200, catch-up 0.1177, Kalshi 0.1181.

Index check: our copy of the target differed from Kalshi's by 0.0866 hundredths of a percent on average over 450 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
