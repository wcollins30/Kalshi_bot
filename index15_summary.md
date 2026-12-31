# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T01:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 90 | 42 | -$128.09 (-14.1%) |  | -1.5c |  |
| catchup | ETH | 90 | 41 | -$64.35 (-7.0%) |  | -0.6c |  |
| catchup | SOL | 89 | 40 | -$177.50 (-19.7%) |  | -1.9c |  |
| catchup | **all** | 269 | 123 | -$369.94 (-13.6%) | -2.0 | -1.3c | -3.7 |
| level | BTC | 82 | 41 | -$36.67 (-4.4%) |  | -2.7c |  |
| level | ETH | 85 | 37 | -$13.21 (-1.5%) |  | -1.8c |  |
| level | SOL | 82 | 31 | -$239.67 (-28.6%) |  | -1.7c |  |
| level | **all** | 249 | 109 | -$289.55 (-11.4%) | -1.3 | -2.0c | -4.7 |
| lastmin | BTC | 12 | 2 | -$89.22 (-71.3%) |  |  |  |
| lastmin | ETH | 8 | 1 | -$43.58 (-52.1%) |  |  |  |
| lastmin | SOL | 12 | 3 | -$64.32 (-51.7%) |  |  |  |
| lastmin | **all** | 32 | 6 | -$197.12 (-59.2%) | -3.1 |  |  |

Prices gone half a second later (do not count): catchup 81, level 69, lastmin 26.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 526 checks. Our level 0.1359, catch-up 0.1333, Kalshi 0.1333.
- ETH: 514 checks. Our level 0.1436, catch-up 0.1447, Kalshi 0.1436.
- SOL: 513 checks. Our level 0.1111, catch-up 0.1081, Kalshi 0.1092.

Index check: our copy of the target differed from Kalshi's by 0.0768 hundredths of a percent on average over 258 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
