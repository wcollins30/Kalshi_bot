# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T07:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 113 | 55 | -$142.93 (-12.5%) |  | -1.7c |  |
| catchup | ETH | 112 | 54 | -$43.61 (-3.8%) |  | -0.6c |  |
| catchup | SOL | 112 | 48 | -$269.54 (-23.8%) |  | -2.3c |  |
| catchup | **all** | 337 | 157 | -$456.08 (-13.4%) | -2.3 | -1.5c | -4.8 |
| level | BTC | 101 | 49 | -$91.21 (-8.9%) |  | -2.8c |  |
| level | ETH | 106 | 46 | -$32.15 (-3.0%) |  | -1.6c |  |
| level | SOL | 103 | 37 | -$345.46 (-32.8%) |  | -1.5c |  |
| level | **all** | 310 | 132 | -$468.82 (-14.8%) | -2.0 | -2.0c | -5.4 |
| lastmin | BTC | 13 | 2 | -$99.74 (-73.5%) |  |  |  |
| lastmin | ETH | 11 | 1 | -$75.24 (-65.3%) |  |  |  |
| lastmin | SOL | 14 | 3 | -$85.53 (-58.8%) |  |  |  |
| lastmin | **all** | 38 | 6 | -$260.51 (-65.7%) | -4.0 |  |  |

Prices gone half a second later (do not count): catchup 108, level 91, lastmin 30.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 665 checks. Our level 0.1250, catch-up 0.1227, Kalshi 0.1227.
- ETH: 654 checks. Our level 0.1329, catch-up 0.1335, Kalshi 0.1331.
- SOL: 652 checks. Our level 0.1126, catch-up 0.1096, Kalshi 0.1102.

Index check: our copy of the target differed from Kalshi's by 0.0750 hundredths of a percent on average over 330 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
