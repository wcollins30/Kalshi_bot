# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T10:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 212 | 94 | -$349.39 (-16.3%) |  | -1.4c |  |
| catchup | ETH | 212 | 107 | -$32.50 (-1.5%) |  | -1.0c |  |
| catchup | SOL | 211 | 96 | -$223.91 (-10.5%) |  | -1.7c |  |
| catchup | **all** | 635 | 297 | -$605.80 (-9.4%) | -2.1 | -1.4c | -5.7 |
| level | BTC | 197 | 94 | -$129.13 (-6.5%) |  | -2.1c |  |
| level | ETH | 200 | 93 | -$47.44 (-2.3%) |  | -1.9c |  |
| level | SOL | 199 | 72 | -$581.55 (-28.6%) |  | -1.4c |  |
| level | **all** | 596 | 259 | -$758.12 (-12.5%) | -2.2 | -1.8c | -7.1 |
| lastmin | BTC | 37 | 9 | -$184.36 (-48.2%) |  |  |  |
| lastmin | ETH | 30 | 7 | -$86.69 (-27.8%) |  |  |  |
| lastmin | SOL | 28 | 11 | -$14.49 (-5.0%) |  |  |  |
| lastmin | **all** | 95 | 27 | -$285.54 (-29.1%) | -2.0 |  |  |

Prices gone half a second later (do not count): catchup 172, level 178, lastmin 66.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1257 checks. Our level 0.1320, catch-up 0.1306, Kalshi 0.1304.
- ETH: 1233 checks. Our level 0.1274, catch-up 0.1283, Kalshi 0.1278.
- SOL: 1235 checks. Our level 0.1273, catch-up 0.1251, Kalshi 0.1254.

Index check: our copy of the target differed from Kalshi's by 0.0756 hundredths of a percent on average over 630 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
