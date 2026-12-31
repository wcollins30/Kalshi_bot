# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T17:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 144 | 70 | -$145.50 (-10.0%) |  | -1.6c |  |
| catchup | ETH | 144 | 73 | $4.33 (+0.3%) |  | -0.9c |  |
| catchup | SOL | 143 | 63 | -$240.42 (-16.6%) |  | -2.0c |  |
| catchup | **all** | 431 | 206 | -$381.59 (-8.7%) | -1.6 | -1.5c | -5.0 |
| level | BTC | 130 | 60 | -$146.94 (-11.1%) |  | -2.6c |  |
| level | ETH | 135 | 60 | -$38.24 (-2.8%) |  | -2.0c |  |
| level | SOL | 131 | 50 | -$337.99 (-25.2%) |  | -1.5c |  |
| level | **all** | 396 | 170 | -$523.17 (-13.0%) | -1.9 | -2.0c | -6.4 |
| lastmin | BTC | 15 | 2 | -$120.93 (-77.1%) |  |  |  |
| lastmin | ETH | 14 | 2 | -$83.12 (-56.9%) |  |  |  |
| lastmin | SOL | 18 | 5 | -$38.34 (-20.6%) |  |  |  |
| lastmin | **all** | 47 | 9 | -$242.39 (-49.5%) | -2.6 |  |  |

Prices gone half a second later (do not count): catchup 129, level 121, lastmin 35.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 853 checks. Our level 0.1198, catch-up 0.1177, Kalshi 0.1175.
- ETH: 837 checks. Our level 0.1285, catch-up 0.1287, Kalshi 0.1283.
- SOL: 834 checks. Our level 0.1204, catch-up 0.1180, Kalshi 0.1184.

Index check: our copy of the target differed from Kalshi's by 0.0855 hundredths of a percent on average over 426 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
