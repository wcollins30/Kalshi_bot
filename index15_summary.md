# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T02:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 91 | 42 | -$138.24 (-15.0%) |  | -1.6c |  |
| catchup | ETH | 91 | 42 | -$56.57 (-6.1%) |  | -0.6c |  |
| catchup | SOL | 90 | 41 | -$168.72 (-18.5%) |  | -1.8c |  |
| catchup | **all** | 272 | 125 | -$363.53 (-13.2%) | -1.9 | -1.4c | -3.9 |
| level | BTC | 83 | 41 | -$46.83 (-5.6%) |  | -2.8c |  |
| level | ETH | 87 | 37 | -$34.14 (-3.8%) |  | -1.8c |  |
| level | SOL | 83 | 31 | -$249.99 (-29.4%) |  | -1.6c |  |
| level | **all** | 253 | 109 | -$330.96 (-12.8%) | -1.5 | -2.1c | -4.8 |
| lastmin | BTC | 12 | 2 | -$89.22 (-71.3%) |  |  |  |
| lastmin | ETH | 8 | 1 | -$43.58 (-52.1%) |  |  |  |
| lastmin | SOL | 12 | 3 | -$64.32 (-51.7%) |  |  |  |
| lastmin | **all** | 32 | 6 | -$197.12 (-59.2%) | -3.1 |  |  |

Prices gone half a second later (do not count): catchup 83, level 70, lastmin 26.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 536 checks. Our level 0.1345, catch-up 0.1318, Kalshi 0.1318.
- ETH: 525 checks. Our level 0.1413, catch-up 0.1422, Kalshi 0.1412.
- SOL: 524 checks. Our level 0.1108, catch-up 0.1077, Kalshi 0.1087.

Index check: our copy of the target differed from Kalshi's by 0.0765 hundredths of a percent on average over 264 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
