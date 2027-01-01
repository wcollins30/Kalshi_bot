# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T05:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 190 | 85 | -$321.82 (-16.7%) |  | -1.5c |  |
| catchup | ETH | 190 | 97 | $29.13 (+1.5%) |  | -0.8c |  |
| catchup | SOL | 189 | 90 | -$123.72 (-6.5%) |  | -1.7c |  |
| catchup | **all** | 569 | 272 | -$416.41 (-7.2%) | -1.5 | -1.3c | -5.4 |
| level | BTC | 175 | 82 | -$157.83 (-8.9%) |  | -2.4c |  |
| level | ETH | 178 | 83 | $2.96 (+0.2%) |  | -2.0c |  |
| level | SOL | 177 | 65 | -$480.49 (-26.6%) |  | -1.3c |  |
| level | **all** | 530 | 230 | -$635.36 (-11.8%) | -1.9 | -1.9c | -7.0 |
| lastmin | BTC | 32 | 8 | -$147.56 (-44.6%) |  |  |  |
| lastmin | ETH | 26 | 6 | -$56.21 (-20.8%) |  |  |  |
| lastmin | SOL | 26 | 9 | -$39.36 (-14.7%) |  |  |  |
| lastmin | **all** | 84 | 23 | -$243.13 (-28.0%) | -1.7 |  |  |

Prices gone half a second later (do not count): catchup 155, level 163, lastmin 59.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1125 checks. Our level 0.1289, catch-up 0.1268, Kalshi 0.1268.
- ETH: 1104 checks. Our level 0.1308, catch-up 0.1315, Kalshi 0.1311.
- SOL: 1103 checks. Our level 0.1277, catch-up 0.1253, Kalshi 0.1257.

Index check: our copy of the target differed from Kalshi's by 0.0802 hundredths of a percent on average over 564 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
