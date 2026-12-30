# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T17:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 56 | 25 | -$117.89 (-20.8%) |  | -1.2c |  |
| catchup | ETH | 56 | 24 | -$61.52 (-10.8%) |  | -1.2c |  |
| catchup | SOL | 56 | 27 | -$93.97 (-16.6%) |  | -1.7c |  |
| catchup | **all** | 168 | 76 | -$273.38 (-16.1%) | -1.8 | -1.4c | -3.6 |
| level | BTC | 51 | 26 | -$2.24 (-0.4%) |  | -2.7c |  |
| level | ETH | 52 | 25 | $75.65 (+14.3%) |  | -1.3c |  |
| level | SOL | 51 | 21 | -$115.52 (-22.2%) |  | -2.2c |  |
| level | **all** | 154 | 72 | -$42.11 (-2.7%) | -0.2 | -2.1c | -3.8 |
| lastmin | BTC | 6 | 1 | -$52.13 (-83.9%) |  |  |  |
| lastmin | ETH | 5 | 1 | -$12.07 (-23.2%) |  |  |  |
| lastmin | SOL | 10 | 3 | -$43.59 (-42.1%) |  |  |  |
| lastmin | **all** | 21 | 5 | -$107.79 (-49.5%) | -1.7 |  |  |

Prices gone half a second later (do not count): catchup 47, level 43, lastmin 17.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 328 checks. Our level 0.1192, catch-up 0.1173, Kalshi 0.1179.
- ETH: 322 checks. Our level 0.1539, catch-up 0.1568, Kalshi 0.1553.
- SOL: 320 checks. Our level 0.1059, catch-up 0.1034, Kalshi 0.1050.

Index check: our copy of the target differed from Kalshi's by 0.0757 hundredths of a percent on average over 156 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
