# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T10:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 305 | 141 | -$351.71 (-11.4%) |  | -1.2c |  |
| catchup | ETH | 304 | 148 | -$109.93 (-3.6%) |  | -1.2c |  |
| catchup | SOL | 304 | 141 | -$229.64 (-7.5%) |  | -1.6c |  |
| catchup | **all** | 913 | 430 | -$691.28 (-7.5%) | -2.0 | -1.3c | -6.7 |
| level | BTC | 287 | 135 | -$232.22 (-8.0%) |  | -2.2c |  |
| level | ETH | 285 | 129 | -$61.07 (-2.1%) |  | -2.0c |  |
| level | SOL | 288 | 111 | -$465.09 (-15.8%) |  | -1.3c |  |
| level | **all** | 860 | 375 | -$758.38 (-8.7%) | -1.7 | -1.9c | -8.2 |
| lastmin | BTC | 48 | 11 | -$235.76 (-47.4%) |  |  |  |
| lastmin | ETH | 41 | 13 | $66.98 (+15.8%) |  |  |  |
| lastmin | SOL | 39 | 12 | -$54.24 (-13.5%) |  |  |  |
| lastmin | **all** | 128 | 36 | -$223.02 (-16.8%) | -1.1 |  |  |

Prices gone half a second later (do not count): catchup 252, level 245, lastmin 87.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1813 checks. Our level 0.1323, catch-up 0.1314, Kalshi 0.1311.
- ETH: 1781 checks. Our level 0.1294, catch-up 0.1295, Kalshi 0.1296.
- SOL: 1780 checks. Our level 0.1322, catch-up 0.1319, Kalshi 0.1319.

Index check: our copy of the target differed from Kalshi's by 0.0800 hundredths of a percent on average over 912 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
