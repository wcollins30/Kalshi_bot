# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T12:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 123 | 60 | -$141.66 (-11.4%) |  | -1.8c |  |
| catchup | ETH | 122 | 58 | -$55.03 (-4.5%) |  | -0.9c |  |
| catchup | SOL | 122 | 52 | -$282.95 (-22.9%) |  | -2.2c |  |
| catchup | **all** | 367 | 170 | -$479.64 (-12.9%) | -2.2 | -1.6c | -5.2 |
| level | BTC | 110 | 51 | -$126.54 (-11.3%) |  | -2.8c |  |
| level | ETH | 116 | 49 | -$61.95 (-5.2%) |  | -1.7c |  |
| level | SOL | 112 | 40 | -$373.67 (-32.6%) |  | -1.6c |  |
| level | **all** | 338 | 140 | -$562.16 (-16.3%) | -2.2 | -2.0c | -5.8 |
| lastmin | BTC | 13 | 2 | -$99.74 (-73.5%) |  |  |  |
| lastmin | ETH | 12 | 1 | -$85.66 (-68.2%) |  |  |  |
| lastmin | SOL | 14 | 3 | -$85.53 (-58.8%) |  |  |  |
| lastmin | **all** | 39 | 6 | -$270.93 (-66.6%) | -4.2 |  |  |

Prices gone half a second later (do not count): catchup 116, level 99, lastmin 31.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 724 checks. Our level 0.1243, catch-up 0.1216, Kalshi 0.1216.
- ETH: 713 checks. Our level 0.1338, catch-up 0.1339, Kalshi 0.1335.
- SOL: 708 checks. Our level 0.1105, catch-up 0.1073, Kalshi 0.1081.

Index check: our copy of the target differed from Kalshi's by 0.0727 hundredths of a percent on average over 360 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
