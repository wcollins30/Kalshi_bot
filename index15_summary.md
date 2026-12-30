# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T09:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 26 | 11 | -$70.07 (-26.7%) |  | -0.9c |  |
| catchup | ETH | 27 | 11 | -$47.01 (-17.1%) |  | -1.4c |  |
| catchup | SOL | 27 | 13 | -$40.32 (-14.8%) |  | -1.1c |  |
| catchup | **all** | 80 | 35 | -$157.40 (-19.4%) | -1.4 | -1.1c | -2.0 |
| level | BTC | 22 | 10 | -$17.81 (-7.9%) |  | -2.1c |  |
| level | ETH | 22 | 10 | $23.11 (+10.3%) |  | -1.6c |  |
| level | SOL | 23 | 9 | -$64.15 (-27.3%) |  | -3.0c |  |
| level | **all** | 67 | 29 | -$58.85 (-8.6%) | -0.5 | -1.8c | -2.5 |
| lastmin | BTC | 2 | 1 | -$9.83 (-49.6%) |  |  |  |
| lastmin | ETH | 3 | 1 | $8.67 (+27.7%) |  |  |  |
| lastmin | SOL | 3 | 0 | -$31.61 (-100.0%) |  |  |  |
| lastmin | **all** | 8 | 2 | -$32.77 (-39.6%) | -0.8 |  |  |

Prices gone half a second later (do not count): catchup 24, level 13, lastmin 5.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 151 checks. Our level 0.0872, catch-up 0.0839, Kalshi 0.0831.
- ETH: 149 checks. Our level 0.1072, catch-up 0.1077, Kalshi 0.1081.
- SOL: 145 checks. Our level 0.0866, catch-up 0.0814, Kalshi 0.0810.

Index check: our copy of the target differed from Kalshi's by 0.0734 hundredths of a percent on average over 66 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
