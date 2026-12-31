# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T20:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 154 | 73 | -$192.41 (-12.3%) |  | -1.7c |  |
| catchup | ETH | 154 | 78 | $4.91 (+0.3%) |  | -0.9c |  |
| catchup | SOL | 153 | 68 | -$250.44 (-16.2%) |  | -1.9c |  |
| catchup | **all** | 461 | 219 | -$437.94 (-9.4%) | -1.8 | -1.5c | -5.1 |
| level | BTC | 140 | 63 | -$180.58 (-12.7%) |  | -2.6c |  |
| level | ETH | 145 | 65 | -$18.19 (-1.2%) |  | -1.7c |  |
| level | SOL | 141 | 53 | -$361.46 (-25.0%) |  | -1.6c |  |
| level | **all** | 426 | 181 | -$560.23 (-12.9%) | -1.9 | -1.9c | -6.6 |
| lastmin | BTC | 20 | 3 | -$150.80 (-72.2%) |  |  |  |
| lastmin | ETH | 19 | 4 | -$51.95 (-26.2%) |  |  |  |
| lastmin | SOL | 21 | 7 | -$43.63 (-20.1%) |  |  |  |
| lastmin | **all** | 60 | 14 | -$246.38 (-39.5%) | -2.2 |  |  |

Prices gone half a second later (do not count): catchup 137, level 130, lastmin 40.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 913 checks. Our level 0.1219, catch-up 0.1198, Kalshi 0.1195.
- ETH: 896 checks. Our level 0.1305, catch-up 0.1306, Kalshi 0.1304.
- SOL: 894 checks. Our level 0.1211, catch-up 0.1187, Kalshi 0.1192.

Index check: our copy of the target differed from Kalshi's by 0.0861 hundredths of a percent on average over 456 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
