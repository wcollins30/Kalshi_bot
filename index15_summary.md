# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T15:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 50 | 22 | -$114.28 (-22.7%) |  | -1.1c |  |
| catchup | ETH | 51 | 21 | -$62.33 (-12.0%) |  | -1.2c |  |
| catchup | SOL | 51 | 25 | -$74.03 (-14.4%) |  | -1.8c |  |
| catchup | **all** | 152 | 68 | -$250.64 (-16.3%) | -1.7 | -1.4c | -3.2 |
| level | BTC | 45 | 23 | $5.35 (+1.2%) |  | -1.9c |  |
| level | ETH | 46 | 23 | $88.43 (+18.9%) |  | -1.4c |  |
| level | SOL | 46 | 21 | -$63.64 (-13.6%) |  | -2.3c |  |
| level | **all** | 137 | 67 | $30.14 (+2.2%) | +0.2 | -1.8c | -3.3 |
| lastmin | BTC | 6 | 1 | -$52.13 (-83.9%) |  |  |  |
| lastmin | ETH | 5 | 1 | -$12.07 (-23.2%) |  |  |  |
| lastmin | SOL | 10 | 3 | -$43.59 (-42.1%) |  |  |  |
| lastmin | **all** | 21 | 5 | -$107.79 (-49.5%) | -1.7 |  |  |

Prices gone half a second later (do not count): catchup 42, level 36, lastmin 17.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 293 checks. Our level 0.1191, catch-up 0.1170, Kalshi 0.1182.
- ETH: 288 checks. Our level 0.1607, catch-up 0.1640, Kalshi 0.1627.
- SOL: 285 checks. Our level 0.1037, catch-up 0.1010, Kalshi 0.1031.

Index check: our copy of the target differed from Kalshi's by 0.0728 hundredths of a percent on average over 138 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
