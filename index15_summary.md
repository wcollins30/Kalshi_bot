# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T23:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 82 | 39 | -$104.31 (-12.6%) |  | -1.5c |  |
| catchup | ETH | 82 | 40 | $7.08 (+0.9%) |  | -0.9c |  |
| catchup | SOL | 81 | 37 | -$145.66 (-17.8%) |  | -1.8c |  |
| catchup | **all** | 245 | 116 | -$242.89 (-9.8%) | -1.4 | -1.4c | -3.7 |
| level | BTC | 75 | 38 | -$30.60 (-4.0%) |  | -2.8c |  |
| level | ETH | 77 | 33 | -$0.56 (-0.1%) |  | -1.5c |  |
| level | SOL | 74 | 27 | -$237.81 (-31.4%) |  | -1.6c |  |
| level | **all** | 226 | 98 | -$268.97 (-11.7%) | -1.3 | -2.0c | -4.3 |
| lastmin | BTC | 10 | 2 | -$68.09 (-65.4%) |  |  |  |
| lastmin | ETH | 8 | 1 | -$43.58 (-52.1%) |  |  |  |
| lastmin | SOL | 12 | 3 | -$64.32 (-51.7%) |  |  |  |
| lastmin | **all** | 30 | 6 | -$175.99 (-56.4%) | -2.7 |  |  |

Prices gone half a second later (do not count): catchup 73, level 63, lastmin 25.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 479 checks. Our level 0.1328, catch-up 0.1290, Kalshi 0.1294.
- ETH: 471 checks. Our level 0.1512, catch-up 0.1522, Kalshi 0.1510.
- SOL: 466 checks. Our level 0.1108, catch-up 0.1073, Kalshi 0.1085.

Index check: our copy of the target differed from Kalshi's by 0.0750 hundredths of a percent on average over 234 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
