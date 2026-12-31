# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T22:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 162 | 77 | -$211.14 (-12.9%) |  | -1.7c |  |
| catchup | ETH | 162 | 82 | -$7.13 (-0.4%) |  | -1.0c |  |
| catchup | SOL | 161 | 75 | -$204.23 (-12.5%) |  | -1.8c |  |
| catchup | **all** | 485 | 234 | -$422.50 (-8.6%) | -1.7 | -1.5c | -5.4 |
| level | BTC | 147 | 67 | -$181.40 (-12.1%) |  | -2.5c |  |
| level | ETH | 151 | 68 | -$25.28 (-1.6%) |  | -1.8c |  |
| level | SOL | 149 | 54 | -$427.47 (-28.0%) |  | -1.5c |  |
| level | **all** | 447 | 189 | -$634.15 (-13.9%) | -2.1 | -2.0c | -6.7 |
| lastmin | BTC | 22 | 4 | -$160.87 (-70.3%) |  |  |  |
| lastmin | ETH | 21 | 6 | -$4.40 (-2.0%) |  |  |  |
| lastmin | SOL | 22 | 7 | -$54.10 (-23.8%) |  |  |  |
| lastmin | **all** | 65 | 17 | -$219.37 (-32.5%) | -1.8 |  |  |

Prices gone half a second later (do not count): catchup 142, level 137, lastmin 44.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 959 checks. Our level 0.1236, catch-up 0.1215, Kalshi 0.1213.
- ETH: 943 checks. Our level 0.1310, catch-up 0.1311, Kalshi 0.1306.
- SOL: 940 checks. Our level 0.1201, catch-up 0.1175, Kalshi 0.1178.

Index check: our copy of the target differed from Kalshi's by 0.0841 hundredths of a percent on average over 480 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
