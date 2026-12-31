# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T15:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 135 | 68 | -$92.39 (-6.8%) |  | -1.7c |  |
| catchup | ETH | 134 | 68 | $1.38 (+0.1%) |  | -0.7c |  |
| catchup | SOL | 133 | 57 | -$250.36 (-18.6%) |  | -2.2c |  |
| catchup | **all** | 402 | 193 | -$341.37 (-8.4%) | -1.5 | -1.5c | -5.1 |
| level | BTC | 120 | 57 | -$142.94 (-11.7%) |  | -2.7c |  |
| level | ETH | 125 | 54 | -$88.40 (-6.9%) |  | -1.8c |  |
| level | SOL | 121 | 44 | -$373.24 (-30.1%) |  | -1.6c |  |
| level | **all** | 366 | 155 | -$604.58 (-16.2%) | -2.3 | -2.0c | -6.1 |
| lastmin | BTC | 13 | 2 | -$99.74 (-73.5%) |  |  |  |
| lastmin | ETH | 12 | 1 | -$85.66 (-68.2%) |  |  |  |
| lastmin | SOL | 16 | 4 | -$93.21 (-56.4%) |  |  |  |
| lastmin | **all** | 41 | 7 | -$278.61 (-65.3%) | -4.2 |  |  |

Prices gone half a second later (do not count): catchup 122, level 108, lastmin 33.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 795 checks. Our level 0.1193, catch-up 0.1171, Kalshi 0.1168.
- ETH: 782 checks. Our level 0.1271, catch-up 0.1272, Kalshi 0.1267.
- SOL: 777 checks. Our level 0.1206, catch-up 0.1179, Kalshi 0.1185.

Index check: our copy of the target differed from Kalshi's by 0.0787 hundredths of a percent on average over 396 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
