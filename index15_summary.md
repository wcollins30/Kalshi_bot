# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T13:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 129 | 65 | -$82.91 (-6.4%) |  | -1.7c |  |
| catchup | ETH | 128 | 62 | -$42.18 (-3.3%) |  | -0.7c |  |
| catchup | SOL | 128 | 56 | -$265.37 (-20.5%) |  | -2.2c |  |
| catchup | **all** | 385 | 183 | -$390.46 (-10.0%) | -1.7 | -1.5c | -5.1 |
| level | BTC | 115 | 53 | -$146.48 (-12.5%) |  | -2.7c |  |
| level | ETH | 121 | 51 | -$88.98 (-7.2%) |  | -1.6c |  |
| level | SOL | 117 | 43 | -$363.55 (-30.3%) |  | -1.6c |  |
| level | **all** | 353 | 147 | -$599.01 (-16.6%) | -2.3 | -2.0c | -5.9 |
| lastmin | BTC | 13 | 2 | -$99.74 (-73.5%) |  |  |  |
| lastmin | ETH | 12 | 1 | -$85.66 (-68.2%) |  |  |  |
| lastmin | SOL | 15 | 3 | -$95.70 (-61.5%) |  |  |  |
| lastmin | **all** | 40 | 6 | -$281.10 (-67.4%) | -4.3 |  |  |

Prices gone half a second later (do not count): catchup 119, level 104, lastmin 31.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 760 checks. Our level 0.1214, catch-up 0.1188, Kalshi 0.1187.
- ETH: 749 checks. Our level 0.1298, catch-up 0.1296, Kalshi 0.1293.
- SOL: 742 checks. Our level 0.1180, catch-up 0.1153, Kalshi 0.1159.

Index check: our copy of the target differed from Kalshi's by 0.0753 hundredths of a percent on average over 378 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
