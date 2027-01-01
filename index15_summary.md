# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T08:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 204 | 90 | -$375.15 (-18.2%) |  | -1.4c |  |
| catchup | ETH | 204 | 103 | -$16.91 (-0.8%) |  | -0.9c |  |
| catchup | SOL | 203 | 92 | -$226.46 (-11.0%) |  | -1.8c |  |
| catchup | **all** | 611 | 285 | -$618.52 (-10.0%) | -2.2 | -1.4c | -5.6 |
| level | BTC | 189 | 90 | -$145.20 (-7.6%) |  | -2.3c |  |
| level | ETH | 192 | 89 | -$35.50 (-1.8%) |  | -2.0c |  |
| level | SOL | 191 | 69 | -$554.30 (-28.4%) |  | -1.4c |  |
| level | **all** | 572 | 248 | -$735.00 (-12.6%) | -2.2 | -1.9c | -7.2 |
| lastmin | BTC | 35 | 8 | -$178.71 (-49.4%) |  |  |  |
| lastmin | ETH | 29 | 7 | -$76.24 (-25.3%) |  |  |  |
| lastmin | SOL | 28 | 11 | -$14.49 (-5.0%) |  |  |  |
| lastmin | **all** | 92 | 26 | -$269.44 (-28.3%) | -1.8 |  |  |

Prices gone half a second later (do not count): catchup 167, level 172, lastmin 65.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1209 checks. Our level 0.1283, catch-up 0.1265, Kalshi 0.1263.
- ETH: 1186 checks. Our level 0.1282, catch-up 0.1290, Kalshi 0.1285.
- SOL: 1187 checks. Our level 0.1281, catch-up 0.1257, Kalshi 0.1258.

Index check: our copy of the target differed from Kalshi's by 0.0773 hundredths of a percent on average over 606 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
