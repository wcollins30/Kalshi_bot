# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T13:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 222 | 97 | -$390.81 (-17.4%) |  | -1.5c |  |
| catchup | ETH | 222 | 111 | -$57.31 (-2.5%) |  | -0.9c |  |
| catchup | SOL | 221 | 101 | -$244.21 (-10.9%) |  | -1.7c |  |
| catchup | **all** | 665 | 309 | -$692.33 (-10.3%) | -2.4 | -1.4c | -5.8 |
| level | BTC | 207 | 99 | -$136.77 (-6.5%) |  | -2.2c |  |
| level | ETH | 209 | 98 | -$26.54 (-1.2%) |  | -2.1c |  |
| level | SOL | 208 | 76 | -$604.59 (-28.5%) |  | -1.4c |  |
| level | **all** | 624 | 273 | -$767.90 (-12.1%) | -2.2 | -2.0c | -7.2 |
| lastmin | BTC | 37 | 9 | -$184.36 (-48.2%) |  |  |  |
| lastmin | ETH | 30 | 7 | -$86.69 (-27.8%) |  |  |  |
| lastmin | SOL | 28 | 11 | -$14.49 (-5.0%) |  |  |  |
| lastmin | **all** | 95 | 27 | -$285.54 (-29.1%) | -2.0 |  |  |

Prices gone half a second later (do not count): catchup 183, level 180, lastmin 66.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1317 checks. Our level 0.1285, catch-up 0.1270, Kalshi 0.1267.
- ETH: 1293 checks. Our level 0.1248, catch-up 0.1258, Kalshi 0.1252.
- SOL: 1293 checks. Our level 0.1248, catch-up 0.1226, Kalshi 0.1229.

Index check: our copy of the target differed from Kalshi's by 0.0739 hundredths of a percent on average over 660 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
