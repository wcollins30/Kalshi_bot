# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T22:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 164 | 79 | -$194.03 (-11.7%) |  | -1.6c |  |
| catchup | ETH | 164 | 83 | -$14.61 (-0.9%) |  | -1.1c |  |
| catchup | SOL | 163 | 75 | -$223.99 (-13.6%) |  | -1.9c |  |
| catchup | **all** | 491 | 237 | -$432.63 (-8.7%) | -1.7 | -1.5c | -5.5 |
| level | BTC | 149 | 69 | -$155.34 (-10.3%) |  | -2.5c |  |
| level | ETH | 153 | 70 | -$12.18 (-0.8%) |  | -1.8c |  |
| level | SOL | 151 | 56 | -$394.90 (-25.5%) |  | -1.4c |  |
| level | **all** | 453 | 195 | -$562.42 (-12.2%) | -1.8 | -1.9c | -6.6 |
| lastmin | BTC | 22 | 4 | -$160.87 (-70.3%) |  |  |  |
| lastmin | ETH | 22 | 6 | -$14.43 (-6.3%) |  |  |  |
| lastmin | SOL | 22 | 7 | -$54.10 (-23.8%) |  |  |  |
| lastmin | **all** | 66 | 17 | -$229.40 (-33.5%) | -1.9 |  |  |

Prices gone half a second later (do not count): catchup 142, level 139, lastmin 45.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 970 checks. Our level 0.1247, catch-up 0.1227, Kalshi 0.1224.
- ETH: 954 checks. Our level 0.1301, catch-up 0.1305, Kalshi 0.1299.
- SOL: 952 checks. Our level 0.1197, catch-up 0.1171, Kalshi 0.1175.

Index check: our copy of the target differed from Kalshi's by 0.0839 hundredths of a percent on average over 486 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
