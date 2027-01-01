# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T00:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 170 | 81 | -$198.04 (-11.5%) |  | -1.5c |  |
| catchup | ETH | 170 | 87 | $2.04 (+0.1%) |  | -1.1c |  |
| catchup | SOL | 169 | 77 | -$233.33 (-13.6%) |  | -1.8c |  |
| catchup | **all** | 509 | 245 | -$429.33 (-8.3%) | -1.7 | -1.5c | -5.5 |
| level | BTC | 155 | 72 | -$155.84 (-9.9%) |  | -2.7c |  |
| level | ETH | 159 | 73 | -$0.63 (-0.0%) |  | -1.9c |  |
| level | SOL | 157 | 57 | -$440.64 (-27.4%) |  | -1.4c |  |
| level | **all** | 471 | 202 | -$597.11 (-12.4%) | -1.9 | -2.0c | -6.9 |
| lastmin | BTC | 22 | 4 | -$160.87 (-70.3%) |  |  |  |
| lastmin | ETH | 23 | 6 | -$25.01 (-10.5%) |  |  |  |
| lastmin | SOL | 24 | 9 | -$18.82 (-7.6%) |  |  |  |
| lastmin | **all** | 69 | 19 | -$204.70 (-28.6%) | -1.6 |  |  |

Prices gone half a second later (do not count): catchup 144, level 143, lastmin 47.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1005 checks. Our level 0.1250, catch-up 0.1229, Kalshi 0.1226.
- ETH: 988 checks. Our level 0.1300, catch-up 0.1306, Kalshi 0.1300.
- SOL: 987 checks. Our level 0.1219, catch-up 0.1194, Kalshi 0.1197.

Index check: our copy of the target differed from Kalshi's by 0.0829 hundredths of a percent on average over 504 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
