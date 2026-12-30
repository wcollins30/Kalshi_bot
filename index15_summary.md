# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T11:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 32 | 13 | -$79.84 (-24.7%) |  | -0.7c |  |
| catchup | ETH | 33 | 13 | -$60.29 (-18.0%) |  | -1.6c |  |
| catchup | SOL | 33 | 15 | -$50.37 (-15.1%) |  | -1.5c |  |
| catchup | **all** | 98 | 41 | -$190.50 (-19.2%) | -1.6 | -1.3c | -2.2 |
| level | BTC | 28 | 14 | $12.90 (+4.5%) |  | -1.8c |  |
| level | ETH | 28 | 12 | $5.24 (+1.8%) |  | -1.6c |  |
| level | SOL | 29 | 12 | -$70.21 (-23.7%) |  | -3.3c |  |
| level | **all** | 85 | 38 | -$52.07 (-6.0%) | -0.4 | -1.9c | -3.0 |
| lastmin | BTC | 2 | 1 | -$9.83 (-49.6%) |  |  |  |
| lastmin | ETH | 4 | 1 | -$1.70 (-4.1%) |  |  |  |
| lastmin | SOL | 5 | 2 | -$28.14 (-55.0%) |  |  |  |
| lastmin | **all** | 11 | 4 | -$39.67 (-35.2%) | -0.9 |  |  |

Prices gone half a second later (do not count): catchup 28, level 18, lastmin 8.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 187 checks. Our level 0.1227, catch-up 0.1198, Kalshi 0.1202.
- ETH: 184 checks. Our level 0.1446, catch-up 0.1450, Kalshi 0.1446.
- SOL: 180 checks. Our level 0.0834, catch-up 0.0781, Kalshi 0.0786.

Index check: our copy of the target differed from Kalshi's by 0.0667 hundredths of a percent on average over 84 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
