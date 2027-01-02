# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T05:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 287 | 130 | -$377.52 (-13.0%) |  | -1.2c |  |
| catchup | ETH | 286 | 141 | -$115.62 (-4.0%) |  | -1.1c |  |
| catchup | SOL | 286 | 130 | -$323.35 (-11.2%) |  | -1.6c |  |
| catchup | **all** | 859 | 401 | -$816.49 (-9.4%) | -2.5 | -1.3c | -6.3 |
| level | BTC | 270 | 124 | -$234.72 (-8.6%) |  | -2.1c |  |
| level | ETH | 269 | 122 | -$55.09 (-2.0%) |  | -1.9c |  |
| level | SOL | 270 | 104 | -$444.30 (-16.1%) |  | -1.4c |  |
| level | **all** | 809 | 350 | -$734.11 (-8.9%) | -1.6 | -1.8c | -7.6 |
| lastmin | BTC | 44 | 9 | -$258.13 (-56.6%) |  |  |  |
| lastmin | ETH | 38 | 12 | -$10.76 (-2.7%) |  |  |  |
| lastmin | SOL | 37 | 12 | -$33.21 (-8.7%) |  |  |  |
| lastmin | **all** | 119 | 33 | -$302.10 (-24.5%) | -1.7 |  |  |

Prices gone half a second later (do not count): catchup 243, level 231, lastmin 82.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1705 checks. Our level 0.1317, catch-up 0.1306, Kalshi 0.1303.
- ETH: 1674 checks. Our level 0.1262, catch-up 0.1267, Kalshi 0.1266.
- SOL: 1674 checks. Our level 0.1314, catch-up 0.1308, Kalshi 0.1310.

Index check: our copy of the target differed from Kalshi's by 0.0797 hundredths of a percent on average over 858 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
