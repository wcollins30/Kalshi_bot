# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T18:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 60 | 27 | -$111.00 (-18.3%) |  | -1.3c |  |
| catchup | ETH | 60 | 25 | -$81.75 (-13.4%) |  | -1.2c |  |
| catchup | SOL | 60 | 28 | -$118.92 (-19.6%) |  | -1.7c |  |
| catchup | **all** | 180 | 80 | -$311.67 (-17.1%) | -2.1 | -1.4c | -3.8 |
| level | BTC | 55 | 30 | $30.46 (+5.5%) |  | -2.8c |  |
| level | ETH | 56 | 27 | $75.60 (+13.2%) |  | -1.1c |  |
| level | SOL | 54 | 23 | -$112.33 (-20.3%) |  | -2.0c |  |
| level | **all** | 165 | 80 | -$6.27 (-0.4%) | -0.0 | -2.0c | -3.9 |
| lastmin | BTC | 7 | 1 | -$62.62 (-86.2%) |  |  |  |
| lastmin | ETH | 5 | 1 | -$12.07 (-23.2%) |  |  |  |
| lastmin | SOL | 10 | 3 | -$43.59 (-42.1%) |  |  |  |
| lastmin | **all** | 22 | 5 | -$118.28 (-51.8%) | -1.9 |  |  |

Prices gone half a second later (do not count): catchup 52, level 47, lastmin 19.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 352 checks. Our level 0.1221, catch-up 0.1203, Kalshi 0.1210.
- ETH: 345 checks. Our level 0.1488, catch-up 0.1516, Kalshi 0.1499.
- SOL: 342 checks. Our level 0.1038, catch-up 0.1017, Kalshi 0.1031.

Index check: our copy of the target differed from Kalshi's by 0.0741 hundredths of a percent on average over 168 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
