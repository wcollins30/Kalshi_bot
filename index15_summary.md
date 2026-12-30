# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T07:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 16 | 8 | -$23.33 (-14.5%) |  | -0.1c |  |
| catchup | ETH | 17 | 7 | -$28.34 (-16.3%) |  | -1.2c |  |
| catchup | SOL | 17 | 8 | -$28.76 (-16.6%) |  | -1.5c |  |
| catchup | **all** | 50 | 23 | -$80.43 (-15.8%) | -0.9 | -0.9c | -1.5 |
| level | BTC | 14 | 5 | -$34.42 (-23.8%) |  | -1.2c |  |
| level | ETH | 13 | 4 | -$35.33 (-26.3%) |  | -1.1c |  |
| level | SOL | 14 | 3 | -$74.31 (-51.5%) |  | -4.8c |  |
| level | **all** | 41 | 12 | -$144.06 (-34.1%) | -1.8 | -1.7c | -1.6 |
| lastmin | BTC | 1 | 0 | -$10.59 (-100.0%) |  |  |  |
| lastmin | ETH | 2 | 1 | $19.30 (+93.2%) |  |  |  |
| lastmin | SOL | 3 | 0 | -$31.61 (-100.0%) |  |  |  |
| lastmin | **all** | 6 | 1 | -$22.90 (-36.4%) | +0.0 |  |  |

Prices gone half a second later (do not count): catchup 15, level 6, lastmin 3.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 91 checks. Our level 0.0708, catch-up 0.0661, Kalshi 0.0660.
- ETH: 90 checks. Our level 0.0982, catch-up 0.0993, Kalshi 0.1007.
- SOL: 88 checks. Our level 0.0882, catch-up 0.0842, Kalshi 0.0832.

Index check: our copy of the target differed from Kalshi's by 0.0661 hundredths of a percent on average over 36 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
