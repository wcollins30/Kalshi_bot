# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T04:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 281 | 125 | -$432.64 (-15.2%) |  | -1.2c |  |
| catchup | ETH | 280 | 137 | -$129.83 (-4.6%) |  | -1.1c |  |
| catchup | SOL | 280 | 126 | -$329.70 (-11.6%) |  | -1.7c |  |
| catchup | **all** | 841 | 388 | -$892.17 (-10.5%) | -2.8 | -1.3c | -6.5 |
| level | BTC | 264 | 120 | -$238.70 (-8.9%) |  | -2.2c |  |
| level | ETH | 264 | 119 | -$73.97 (-2.7%) |  | -1.9c |  |
| level | SOL | 265 | 100 | -$455.50 (-16.8%) |  | -1.3c |  |
| level | **all** | 793 | 339 | -$768.17 (-9.5%) | -1.7 | -1.8c | -7.6 |
| lastmin | BTC | 42 | 9 | -$237.24 (-54.5%) |  |  |  |
| lastmin | ETH | 38 | 12 | -$10.76 (-2.7%) |  |  |  |
| lastmin | SOL | 35 | 12 | -$12.18 (-3.4%) |  |  |  |
| lastmin | **all** | 115 | 33 | -$260.18 (-21.9%) | -1.5 |  |  |

Prices gone half a second later (do not count): catchup 238, level 226, lastmin 80.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1670 checks. Our level 0.1310, catch-up 0.1299, Kalshi 0.1297.
- ETH: 1639 checks. Our level 0.1272, catch-up 0.1278, Kalshi 0.1277.
- SOL: 1639 checks. Our level 0.1317, catch-up 0.1308, Kalshi 0.1310.

Index check: our copy of the target differed from Kalshi's by 0.0787 hundredths of a percent on average over 840 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
