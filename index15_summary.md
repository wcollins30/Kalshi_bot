# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T11:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 214 | 96 | -$322.98 (-14.9%) |  | -1.4c |  |
| catchup | ETH | 214 | 109 | -$14.07 (-0.6%) |  | -1.0c |  |
| catchup | SOL | 213 | 97 | -$229.73 (-10.6%) |  | -1.7c |  |
| catchup | **all** | 641 | 302 | -$566.78 (-8.7%) | -2.0 | -1.4c | -5.7 |
| level | BTC | 199 | 96 | -$102.40 (-5.1%) |  | -2.1c |  |
| level | ETH | 202 | 94 | -$43.14 (-2.1%) |  | -2.0c |  |
| level | SOL | 201 | 73 | -$583.99 (-28.5%) |  | -1.4c |  |
| level | **all** | 602 | 263 | -$729.53 (-11.9%) | -2.1 | -1.9c | -7.2 |
| lastmin | BTC | 37 | 9 | -$184.36 (-48.2%) |  |  |  |
| lastmin | ETH | 30 | 7 | -$86.69 (-27.8%) |  |  |  |
| lastmin | SOL | 28 | 11 | -$14.49 (-5.0%) |  |  |  |
| lastmin | **all** | 95 | 27 | -$285.54 (-29.1%) | -2.0 |  |  |

Prices gone half a second later (do not count): catchup 173, level 179, lastmin 66.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1269 checks. Our level 0.1317, catch-up 0.1303, Kalshi 0.1301.
- ETH: 1245 checks. Our level 0.1269, catch-up 0.1278, Kalshi 0.1273.
- SOL: 1246 checks. Our level 0.1270, catch-up 0.1249, Kalshi 0.1252.

Index check: our copy of the target differed from Kalshi's by 0.0752 hundredths of a percent on average over 636 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
