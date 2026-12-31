# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T21:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 158 | 76 | -$186.79 (-11.7%) |  | -1.6c |  |
| catchup | ETH | 158 | 79 | -$15.08 (-0.9%) |  | -1.0c |  |
| catchup | SOL | 157 | 72 | -$209.97 (-13.2%) |  | -1.8c |  |
| catchup | **all** | 473 | 227 | -$411.84 (-8.6%) | -1.6 | -1.5c | -5.3 |
| level | BTC | 143 | 65 | -$180.16 (-12.4%) |  | -2.6c |  |
| level | ETH | 148 | 67 | -$12.53 (-0.8%) |  | -1.8c |  |
| level | SOL | 145 | 53 | -$402.48 (-27.1%) |  | -1.5c |  |
| level | **all** | 436 | 185 | -$595.17 (-13.4%) | -2.0 | -2.0c | -6.6 |
| lastmin | BTC | 21 | 4 | -$150.23 (-68.8%) |  |  |  |
| lastmin | ETH | 21 | 6 | -$4.40 (-2.0%) |  |  |  |
| lastmin | SOL | 21 | 7 | -$43.63 (-20.1%) |  |  |  |
| lastmin | **all** | 63 | 17 | -$198.26 (-30.3%) | -1.6 |  |  |

Prices gone half a second later (do not count): catchup 140, level 134, lastmin 41.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 937 checks. Our level 0.1201, catch-up 0.1181, Kalshi 0.1178.
- ETH: 920 checks. Our level 0.1320, catch-up 0.1322, Kalshi 0.1317.
- SOL: 918 checks. Our level 0.1213, catch-up 0.1188, Kalshi 0.1191.

Index check: our copy of the target differed from Kalshi's by 0.0852 hundredths of a percent on average over 468 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
