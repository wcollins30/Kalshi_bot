# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T14:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 44 | 18 | -$121.37 (-27.3%) |  | -0.7c |  |
| catchup | ETH | 45 | 18 | -$53.73 (-11.7%) |  | -1.5c |  |
| catchup | SOL | 45 | 23 | -$43.17 (-9.5%) |  | -2.0c |  |
| catchup | **all** | 134 | 59 | -$218.27 (-16.1%) | -1.6 | -1.4c | -3.0 |
| level | BTC | 39 | 19 | -$15.17 (-3.8%) |  | -1.8c |  |
| level | ETH | 40 | 18 | $30.86 (+7.6%) |  | -1.9c |  |
| level | SOL | 40 | 17 | -$62.79 (-15.4%) |  | -2.4c |  |
| level | **all** | 119 | 54 | -$47.10 (-3.9%) | -0.3 | -2.0c | -3.4 |
| lastmin | BTC | 4 | 1 | -$31.02 (-75.6%) |  |  |  |
| lastmin | ETH | 4 | 1 | -$1.70 (-4.1%) |  |  |  |
| lastmin | SOL | 8 | 3 | -$22.62 (-27.4%) |  |  |  |
| lastmin | **all** | 16 | 5 | -$55.34 (-33.5%) | -1.0 |  |  |

Prices gone half a second later (do not count): catchup 36, level 31, lastmin 14.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 257 checks. Our level 0.1145, catch-up 0.1119, Kalshi 0.1131.
- ETH: 253 checks. Our level 0.1566, catch-up 0.1583, Kalshi 0.1575.
- SOL: 249 checks. Our level 0.1025, catch-up 0.0987, Kalshi 0.1014.

Index check: our copy of the target differed from Kalshi's by 0.0712 hundredths of a percent on average over 120 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
