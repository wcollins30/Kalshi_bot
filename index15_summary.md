# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T21:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 160 | 77 | -$190.82 (-11.8%) |  | -1.7c |  |
| catchup | ETH | 160 | 81 | -$3.67 (-0.2%) |  | -1.1c |  |
| catchup | SOL | 159 | 74 | -$200.93 (-12.5%) |  | -1.8c |  |
| catchup | **all** | 479 | 232 | -$395.42 (-8.2%) | -1.6 | -1.5c | -5.4 |
| level | BTC | 145 | 66 | -$183.94 (-12.5%) |  | -2.6c |  |
| level | ETH | 149 | 67 | -$23.00 (-1.5%) |  | -1.8c |  |
| level | SOL | 147 | 54 | -$407.07 (-27.0%) |  | -1.5c |  |
| level | **all** | 441 | 187 | -$614.01 (-13.6%) | -2.1 | -2.0c | -6.8 |
| lastmin | BTC | 22 | 4 | -$160.87 (-70.3%) |  |  |  |
| lastmin | ETH | 21 | 6 | -$4.40 (-2.0%) |  |  |  |
| lastmin | SOL | 21 | 7 | -$43.63 (-20.1%) |  |  |  |
| lastmin | **all** | 64 | 17 | -$208.90 (-31.5%) | -1.7 |  |  |

Prices gone half a second later (do not count): catchup 141, level 135, lastmin 42.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 947 checks. Our level 0.1221, catch-up 0.1201, Kalshi 0.1198.
- ETH: 931 checks. Our level 0.1312, catch-up 0.1313, Kalshi 0.1308.
- SOL: 928 checks. Our level 0.1203, catch-up 0.1178, Kalshi 0.1181.

Index check: our copy of the target differed from Kalshi's by 0.0845 hundredths of a percent on average over 474 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
