# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T12:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 36 | 14 | -$100.64 (-27.6%) |  | -0.8c |  |
| catchup | ETH | 37 | 14 | -$82.73 (-22.0%) |  | -1.5c |  |
| catchup | SOL | 37 | 18 | -$37.32 (-10.0%) |  | -1.3c |  |
| catchup | **all** | 110 | 46 | -$220.69 (-19.8%) | -1.7 | -1.2c | -2.2 |
| level | BTC | 31 | 14 | -$17.21 (-5.4%) |  | -1.9c |  |
| level | ETH | 32 | 12 | -$35.68 (-10.9%) |  | -1.9c |  |
| level | SOL | 32 | 12 | -$100.90 (-30.9%) |  | -3.1c |  |
| level | **all** | 95 | 38 | -$153.79 (-15.8%) | -1.2 | -2.2c | -3.2 |
| lastmin | BTC | 2 | 1 | -$9.83 (-49.6%) |  |  |  |
| lastmin | ETH | 4 | 1 | -$1.70 (-4.1%) |  |  |  |
| lastmin | SOL | 5 | 2 | -$28.14 (-55.0%) |  |  |  |
| lastmin | **all** | 11 | 4 | -$39.67 (-35.2%) | -0.9 |  |  |

Prices gone half a second later (do not count): catchup 30, level 20, lastmin 9.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 209 checks. Our level 0.1181, catch-up 0.1149, Kalshi 0.1152.
- ETH: 206 checks. Our level 0.1475, catch-up 0.1462, Kalshi 0.1460.
- SOL: 201 checks. Our level 0.0806, catch-up 0.0753, Kalshi 0.0756.

Index check: our copy of the target differed from Kalshi's by 0.0624 hundredths of a percent on average over 96 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
