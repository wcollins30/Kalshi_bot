# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T07:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 295 | 134 | -$385.92 (-12.9%) |  | -1.2c |  |
| catchup | ETH | 294 | 145 | -$94.49 (-3.2%) |  | -1.1c |  |
| catchup | SOL | 294 | 135 | -$270.20 (-9.1%) |  | -1.6c |  |
| catchup | **all** | 883 | 414 | -$750.61 (-8.4%) | -2.2 | -1.3c | -6.5 |
| level | BTC | 278 | 128 | -$259.01 (-9.2%) |  | -2.1c |  |
| level | ETH | 276 | 123 | -$72.58 (-2.6%) |  | -1.9c |  |
| level | SOL | 278 | 106 | -$464.27 (-16.4%) |  | -1.4c |  |
| level | **all** | 832 | 357 | -$795.86 (-9.4%) | -1.8 | -1.9c | -8.0 |
| lastmin | BTC | 46 | 10 | -$242.08 (-50.7%) |  |  |  |
| lastmin | ETH | 39 | 12 | -$21.01 (-5.2%) |  |  |  |
| lastmin | SOL | 39 | 12 | -$54.24 (-13.5%) |  |  |  |
| lastmin | **all** | 124 | 34 | -$317.33 (-24.7%) | -1.8 |  |  |

Prices gone half a second later (do not count): catchup 250, level 240, lastmin 85.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1753 checks. Our level 0.1320, catch-up 0.1310, Kalshi 0.1307.
- ETH: 1722 checks. Our level 0.1260, catch-up 0.1262, Kalshi 0.1262.
- SOL: 1722 checks. Our level 0.1332, catch-up 0.1329, Kalshi 0.1330.

Index check: our copy of the target differed from Kalshi's by 0.0805 hundredths of a percent on average over 882 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
