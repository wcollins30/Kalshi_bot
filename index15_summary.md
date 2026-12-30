# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T11:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 34 | 13 | -$100.00 (-29.1%) |  | -0.8c |  |
| catchup | ETH | 35 | 13 | -$80.53 (-22.7%) |  | -1.5c |  |
| catchup | SOL | 35 | 16 | -$56.31 (-15.9%) |  | -1.3c |  |
| catchup | **all** | 104 | 42 | -$236.84 (-22.5%) | -1.9 | -1.2c | -2.2 |
| level | BTC | 29 | 14 | $3.39 (+1.1%) |  | -1.9c |  |
| level | ETH | 30 | 12 | -$14.97 (-4.9%) |  | -2.0c |  |
| level | SOL | 30 | 12 | -$80.14 (-26.2%) |  | -3.2c |  |
| level | **all** | 89 | 38 | -$91.72 (-10.1%) | -0.7 | -2.3c | -3.2 |
| lastmin | BTC | 2 | 1 | -$9.83 (-49.6%) |  |  |  |
| lastmin | ETH | 4 | 1 | -$1.70 (-4.1%) |  |  |  |
| lastmin | SOL | 5 | 2 | -$28.14 (-55.0%) |  |  |  |
| lastmin | **all** | 11 | 4 | -$39.67 (-35.2%) | -0.9 |  |  |

Prices gone half a second later (do not count): catchup 30, level 20, lastmin 8.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 198 checks. Our level 0.1190, catch-up 0.1163, Kalshi 0.1164.
- ETH: 195 checks. Our level 0.1451, catch-up 0.1451, Kalshi 0.1446.
- SOL: 191 checks. Our level 0.0808, catch-up 0.0756, Kalshi 0.0760.

Index check: our copy of the target differed from Kalshi's by 0.0649 hundredths of a percent on average over 90 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
