# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T14:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 131 | 66 | -$84.00 (-6.3%) |  | -1.7c |  |
| catchup | ETH | 130 | 64 | -$20.50 (-1.6%) |  | -0.6c |  |
| catchup | SOL | 130 | 56 | -$285.63 (-21.7%) |  | -2.1c |  |
| catchup | **all** | 391 | 186 | -$390.13 (-9.9%) | -1.7 | -1.5c | -4.8 |
| level | BTC | 117 | 55 | -$139.82 (-11.8%) |  | -2.8c |  |
| level | ETH | 123 | 52 | -$96.36 (-7.7%) |  | -1.7c |  |
| level | SOL | 119 | 44 | -$353.46 (-29.0%) |  | -1.6c |  |
| level | **all** | 359 | 151 | -$589.64 (-16.1%) | -2.3 | -2.0c | -6.1 |
| lastmin | BTC | 13 | 2 | -$99.74 (-73.5%) |  |  |  |
| lastmin | ETH | 12 | 1 | -$85.66 (-68.2%) |  |  |  |
| lastmin | SOL | 15 | 3 | -$95.70 (-61.5%) |  |  |  |
| lastmin | **all** | 40 | 6 | -$281.10 (-67.4%) | -4.3 |  |  |

Prices gone half a second later (do not count): catchup 120, level 104, lastmin 31.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 772 checks. Our level 0.1205, catch-up 0.1181, Kalshi 0.1179.
- ETH: 760 checks. Our level 0.1294, catch-up 0.1292, Kalshi 0.1289.
- SOL: 754 checks. Our level 0.1184, catch-up 0.1160, Kalshi 0.1166.

Index check: our copy of the target differed from Kalshi's by 0.0759 hundredths of a percent on average over 384 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
