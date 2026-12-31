# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T23:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 166 | 79 | -$214.07 (-12.7%) |  | -1.6c |  |
| catchup | ETH | 166 | 84 | -$16.33 (-1.0%) |  | -1.1c |  |
| catchup | SOL | 165 | 76 | -$223.08 (-13.3%) |  | -1.9c |  |
| catchup | **all** | 497 | 239 | -$453.48 (-9.0%) | -1.8 | -1.5c | -5.6 |
| level | BTC | 151 | 70 | -$156.59 (-10.2%) |  | -2.5c |  |
| level | ETH | 155 | 71 | -$16.14 (-1.0%) |  | -1.8c |  |
| level | SOL | 153 | 56 | -$414.97 (-26.5%) |  | -1.4c |  |
| level | **all** | 459 | 197 | -$587.70 (-12.6%) | -1.9 | -2.0c | -6.7 |
| lastmin | BTC | 22 | 4 | -$160.87 (-70.3%) |  |  |  |
| lastmin | ETH | 22 | 6 | -$14.43 (-6.3%) |  |  |  |
| lastmin | SOL | 22 | 7 | -$54.10 (-23.8%) |  |  |  |
| lastmin | **all** | 66 | 17 | -$229.40 (-33.5%) | -1.9 |  |  |

Prices gone half a second later (do not count): catchup 143, level 141, lastmin 45.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 982 checks. Our level 0.1251, catch-up 0.1229, Kalshi 0.1227.
- ETH: 966 checks. Our level 0.1295, catch-up 0.1297, Kalshi 0.1291.
- SOL: 964 checks. Our level 0.1202, catch-up 0.1175, Kalshi 0.1178.

Index check: our copy of the target differed from Kalshi's by 0.0835 hundredths of a percent on average over 492 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
