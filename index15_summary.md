# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T20:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 156 | 74 | -$197.62 (-12.5%) |  | -1.6c |  |
| catchup | ETH | 156 | 79 | $5.61 (+0.4%) |  | -1.0c |  |
| catchup | SOL | 155 | 70 | -$227.65 (-14.5%) |  | -1.9c |  |
| catchup | **all** | 467 | 223 | -$419.66 (-8.9%) | -1.7 | -1.5c | -5.2 |
| level | BTC | 141 | 63 | -$190.83 (-13.3%) |  | -2.6c |  |
| level | ETH | 146 | 66 | -$7.43 (-0.5%) |  | -1.8c |  |
| level | SOL | 143 | 53 | -$381.66 (-26.1%) |  | -1.6c |  |
| level | **all** | 430 | 182 | -$579.92 (-13.2%) | -2.0 | -2.0c | -6.8 |
| lastmin | BTC | 20 | 3 | -$150.80 (-72.2%) |  |  |  |
| lastmin | ETH | 20 | 5 | -$15.37 (-7.4%) |  |  |  |
| lastmin | SOL | 21 | 7 | -$43.63 (-20.1%) |  |  |  |
| lastmin | **all** | 61 | 15 | -$209.80 (-33.1%) | -1.7 |  |  |

Prices gone half a second later (do not count): catchup 139, level 132, lastmin 41.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 925 checks. Our level 0.1210, catch-up 0.1189, Kalshi 0.1186.
- ETH: 908 checks. Our level 0.1299, catch-up 0.1300, Kalshi 0.1298.
- SOL: 906 checks. Our level 0.1205, catch-up 0.1179, Kalshi 0.1185.

Index check: our copy of the target differed from Kalshi's by 0.0857 hundredths of a percent on average over 462 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
