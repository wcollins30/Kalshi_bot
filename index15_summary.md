# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T16:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 138 | 70 | -$84.00 (-6.0%) |  | -1.8c |  |
| catchup | ETH | 138 | 71 | $32.94 (+2.4%) |  | -0.9c |  |
| catchup | SOL | 137 | 60 | -$231.96 (-16.7%) |  | -2.1c |  |
| catchup | **all** | 413 | 201 | -$283.02 (-6.8%) | -1.2 | -1.6c | -5.2 |
| level | BTC | 124 | 58 | -$157.78 (-12.5%) |  | -2.7c |  |
| level | ETH | 129 | 57 | -$38.21 (-2.9%) |  | -1.8c |  |
| level | SOL | 125 | 47 | -$339.45 (-26.5%) |  | -1.4c |  |
| level | **all** | 378 | 162 | -$535.44 (-13.9%) | -2.0 | -2.0c | -6.0 |
| lastmin | BTC | 14 | 2 | -$110.39 (-75.4%) |  |  |  |
| lastmin | ETH | 12 | 1 | -$85.66 (-68.2%) |  |  |  |
| lastmin | SOL | 17 | 5 | -$27.70 (-15.8%) |  |  |  |
| lastmin | **all** | 43 | 8 | -$223.75 (-50.0%) | -2.4 |  |  |

Prices gone half a second later (do not count): catchup 123, level 114, lastmin 34.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 817 checks. Our level 0.1199, catch-up 0.1178, Kalshi 0.1176.
- ETH: 803 checks. Our level 0.1282, catch-up 0.1283, Kalshi 0.1280.
- SOL: 799 checks. Our level 0.1200, catch-up 0.1175, Kalshi 0.1182.

Index check: our copy of the target differed from Kalshi's by 0.0828 hundredths of a percent on average over 408 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
