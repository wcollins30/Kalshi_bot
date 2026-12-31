# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T01:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 88 | 42 | -$107.20 (-12.0%) |  | -1.6c |  |
| catchup | ETH | 88 | 41 | -$43.47 (-4.9%) |  | -0.7c |  |
| catchup | SOL | 87 | 39 | -$170.16 (-19.4%) |  | -1.9c |  |
| catchup | **all** | 263 | 122 | -$320.83 (-12.1%) | -1.7 | -1.4c | -3.8 |
| level | BTC | 80 | 40 | -$27.60 (-3.4%) |  | -2.6c |  |
| level | ETH | 83 | 36 | -$4.10 (-0.5%) |  | -1.7c |  |
| level | SOL | 80 | 30 | -$230.59 (-28.2%) |  | -1.7c |  |
| level | **all** | 243 | 106 | -$262.29 (-10.6%) | -1.2 | -2.0c | -4.5 |
| lastmin | BTC | 12 | 2 | -$89.22 (-71.3%) |  |  |  |
| lastmin | ETH | 8 | 1 | -$43.58 (-52.1%) |  |  |  |
| lastmin | SOL | 12 | 3 | -$64.32 (-51.7%) |  |  |  |
| lastmin | **all** | 32 | 6 | -$197.12 (-59.2%) | -3.1 |  |  |

Prices gone half a second later (do not count): catchup 80, level 67, lastmin 26.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 514 checks. Our level 0.1378, catch-up 0.1353, Kalshi 0.1352.
- ETH: 503 checks. Our level 0.1458, catch-up 0.1470, Kalshi 0.1459.
- SOL: 501 checks. Our level 0.1126, catch-up 0.1098, Kalshi 0.1109.

Index check: our copy of the target differed from Kalshi's by 0.0757 hundredths of a percent on average over 252 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
