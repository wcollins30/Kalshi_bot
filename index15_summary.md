# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T22:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 76 | 35 | -$110.71 (-14.4%) |  | -1.2c |  |
| catchup | ETH | 76 | 36 | -$21.86 (-2.8%) |  | -0.8c |  |
| catchup | SOL | 75 | 35 | -$124.22 (-16.4%) |  | -1.3c |  |
| catchup | **all** | 227 | 106 | -$256.79 (-11.2%) | -1.5 | -1.1c | -3.1 |
| level | BTC | 69 | 38 | $31.77 (+4.5%) |  | -2.8c |  |
| level | ETH | 71 | 33 | $61.37 (+8.5%) |  | -1.5c |  |
| level | SOL | 68 | 27 | -$175.93 (-25.3%) |  | -1.7c |  |
| level | **all** | 208 | 98 | -$82.79 (-3.9%) | -0.4 | -1.9c | -4.2 |
| lastmin | BTC | 9 | 2 | -$57.57 (-61.5%) |  |  |  |
| lastmin | ETH | 6 | 1 | -$22.52 (-36.0%) |  |  |  |
| lastmin | SOL | 12 | 3 | -$64.32 (-51.7%) |  |  |  |
| lastmin | **all** | 27 | 6 | -$144.41 (-51.5%) | -2.3 |  |  |

Prices gone half a second later (do not count): catchup 66, level 59, lastmin 22.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 446 checks. Our level 0.1346, catch-up 0.1321, Kalshi 0.1326.
- ETH: 438 checks. Our level 0.1517, catch-up 0.1540, Kalshi 0.1526.
- SOL: 432 checks. Our level 0.1114, catch-up 0.1091, Kalshi 0.1106.

Index check: our copy of the target differed from Kalshi's by 0.0757 hundredths of a percent on average over 216 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
