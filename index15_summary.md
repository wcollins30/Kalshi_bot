# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T18:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 148 | 72 | -$148.43 (-9.9%) |  | -1.7c |  |
| catchup | ETH | 148 | 76 | $23.10 (+1.5%) |  | -0.9c |  |
| catchup | SOL | 147 | 65 | -$248.79 (-16.7%) |  | -1.9c |  |
| catchup | **all** | 443 | 213 | -$374.12 (-8.3%) | -1.5 | -1.5c | -5.0 |
| level | BTC | 134 | 61 | -$160.72 (-11.8%) |  | -2.7c |  |
| level | ETH | 139 | 62 | -$33.65 (-2.4%) |  | -1.7c |  |
| level | SOL | 135 | 50 | -$379.97 (-27.5%) |  | -1.5c |  |
| level | **all** | 408 | 173 | -$574.34 (-13.8%) | -2.0 | -2.0c | -6.4 |
| lastmin | BTC | 17 | 3 | -$119.59 (-67.3%) |  |  |  |
| lastmin | ETH | 16 | 2 | -$104.18 (-62.3%) |  |  |  |
| lastmin | SOL | 19 | 5 | -$48.79 (-24.8%) |  |  |  |
| lastmin | **all** | 52 | 10 | -$272.56 (-50.3%) | -2.8 |  |  |

Prices gone half a second later (do not count): catchup 132, level 126, lastmin 36.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 877 checks. Our level 0.1210, catch-up 0.1188, Kalshi 0.1186.
- ETH: 861 checks. Our level 0.1285, catch-up 0.1284, Kalshi 0.1281.
- SOL: 858 checks. Our level 0.1194, catch-up 0.1168, Kalshi 0.1173.

Index check: our copy of the target differed from Kalshi's by 0.0863 hundredths of a percent on average over 438 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
