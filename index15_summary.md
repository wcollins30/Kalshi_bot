# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T07:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 111 | 55 | -$121.97 (-10.9%) |  | -1.8c |  |
| catchup | ETH | 111 | 54 | -$33.36 (-3.0%) |  | -0.6c |  |
| catchup | SOL | 110 | 48 | -$248.84 (-22.4%) |  | -2.4c |  |
| catchup | **all** | 332 | 157 | -$404.17 (-12.0%) | -2.0 | -1.6c | -4.9 |
| level | BTC | 100 | 48 | -$95.61 (-9.4%) |  | -2.8c |  |
| level | ETH | 105 | 45 | -$37.96 (-3.5%) |  | -1.6c |  |
| level | SOL | 101 | 36 | -$340.96 (-33.0%) |  | -1.6c |  |
| level | **all** | 306 | 129 | -$474.53 (-15.2%) | -2.0 | -2.0c | -5.4 |
| lastmin | BTC | 13 | 2 | -$99.74 (-73.5%) |  |  |  |
| lastmin | ETH | 11 | 1 | -$75.24 (-65.3%) |  |  |  |
| lastmin | SOL | 14 | 3 | -$85.53 (-58.8%) |  |  |  |
| lastmin | **all** | 38 | 6 | -$260.51 (-65.7%) | -4.0 |  |  |

Prices gone half a second later (do not count): catchup 106, level 90, lastmin 30.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 654 checks. Our level 0.1267, catch-up 0.1243, Kalshi 0.1244.
- ETH: 642 checks. Our level 0.1344, catch-up 0.1348, Kalshi 0.1344.
- SOL: 641 checks. Our level 0.1140, catch-up 0.1109, Kalshi 0.1116.

Index check: our copy of the target differed from Kalshi's by 0.0734 hundredths of a percent on average over 324 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
