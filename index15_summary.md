# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T14:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 133 | 68 | -$71.46 (-5.3%) |  | -1.7c |  |
| catchup | ETH | 132 | 66 | -$11.24 (-0.8%) |  | -0.7c |  |
| catchup | SOL | 132 | 56 | -$305.87 (-22.9%) |  | -2.2c |  |
| catchup | **all** | 397 | 190 | -$388.57 (-9.7%) | -1.7 | -1.5c | -5.0 |
| level | BTC | 119 | 56 | -$144.38 (-12.0%) |  | -2.7c |  |
| level | ETH | 124 | 53 | -$90.55 (-7.2%) |  | -1.8c |  |
| level | SOL | 120 | 44 | -$363.68 (-29.6%) |  | -1.6c |  |
| level | **all** | 363 | 153 | -$598.61 (-16.2%) | -2.3 | -2.0c | -6.1 |
| lastmin | BTC | 13 | 2 | -$99.74 (-73.5%) |  |  |  |
| lastmin | ETH | 12 | 1 | -$85.66 (-68.2%) |  |  |  |
| lastmin | SOL | 16 | 4 | -$93.21 (-56.4%) |  |  |  |
| lastmin | **all** | 41 | 7 | -$278.61 (-65.3%) | -4.2 |  |  |

Prices gone half a second later (do not count): catchup 121, level 107, lastmin 32.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 783 checks. Our level 0.1208, catch-up 0.1186, Kalshi 0.1182.
- ETH: 771 checks. Our level 0.1284, catch-up 0.1285, Kalshi 0.1280.
- SOL: 766 checks. Our level 0.1190, catch-up 0.1164, Kalshi 0.1171.

Index check: our copy of the target differed from Kalshi's by 0.0754 hundredths of a percent on average over 390 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
