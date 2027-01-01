# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T06:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 196 | 87 | -$352.81 (-17.8%) |  | -1.4c |  |
| catchup | ETH | 196 | 101 | $34.11 (+1.7%) |  | -0.8c |  |
| catchup | SOL | 195 | 91 | -$169.21 (-8.6%) |  | -1.8c |  |
| catchup | **all** | 587 | 279 | -$487.91 (-8.2%) | -1.8 | -1.3c | -5.4 |
| level | BTC | 181 | 85 | -$157.55 (-8.6%) |  | -2.3c |  |
| level | ETH | 184 | 86 | -$6.30 (-0.3%) |  | -1.9c |  |
| level | SOL | 183 | 66 | -$524.59 (-28.1%) |  | -1.3c |  |
| level | **all** | 548 | 237 | -$688.44 (-12.3%) | -2.1 | -1.9c | -7.0 |
| lastmin | BTC | 34 | 8 | -$168.07 (-47.9%) |  |  |  |
| lastmin | ETH | 27 | 7 | -$55.25 (-19.7%) |  |  |  |
| lastmin | SOL | 27 | 10 | -$37.10 (-13.4%) |  |  |  |
| lastmin | **all** | 88 | 25 | -$260.42 (-28.7%) | -1.8 |  |  |

Prices gone half a second later (do not count): catchup 161, level 165, lastmin 60.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1161 checks. Our level 0.1293, catch-up 0.1272, Kalshi 0.1271.
- ETH: 1138 checks. Our level 0.1308, catch-up 0.1317, Kalshi 0.1312.
- SOL: 1139 checks. Our level 0.1276, catch-up 0.1255, Kalshi 0.1258.

Index check: our copy of the target differed from Kalshi's by 0.0793 hundredths of a percent on average over 582 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
