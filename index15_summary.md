# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T09:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 24 | 10 | -$70.06 (-28.9%) |  | -0.4c |  |
| catchup | ETH | 25 | 10 | -$49.86 (-19.6%) |  | -1.0c |  |
| catchup | SOL | 25 | 12 | -$47.65 (-18.9%) |  | -1.0c |  |
| catchup | **all** | 74 | 32 | -$167.57 (-22.4%) | -1.7 | -0.8c | -1.7 |
| level | BTC | 20 | 9 | -$19.94 (-9.7%) |  | -1.5c |  |
| level | ETH | 20 | 8 | -$37.16 (-18.2%) |  | -1.0c |  |
| level | SOL | 21 | 9 | -$43.72 (-20.4%) |  | -3.7c |  |
| level | **all** | 61 | 26 | -$100.82 (-16.2%) | -1.0 | -1.7c | -2.2 |
| lastmin | BTC | 2 | 1 | -$9.83 (-49.6%) |  |  |  |
| lastmin | ETH | 3 | 1 | $8.67 (+27.7%) |  |  |  |
| lastmin | SOL | 3 | 0 | -$31.61 (-100.0%) |  |  |  |
| lastmin | **all** | 8 | 2 | -$32.77 (-39.6%) | -0.8 |  |  |

Prices gone half a second later (do not count): catchup 22, level 11, lastmin 4.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 139 checks. Our level 0.0826, catch-up 0.0807, Kalshi 0.0798.
- ETH: 137 checks. Our level 0.0907, catch-up 0.0913, Kalshi 0.0923.
- SOL: 133 checks. Our level 0.0868, catch-up 0.0829, Kalshi 0.0823.

Index check: our copy of the target differed from Kalshi's by 0.0713 hundredths of a percent on average over 60 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
