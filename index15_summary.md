# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T18:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 62 | 29 | -$98.02 (-15.7%) |  | -1.2c |  |
| catchup | ETH | 62 | 27 | -$74.29 (-11.8%) |  | -1.1c |  |
| catchup | SOL | 61 | 28 | -$129.37 (-21.0%) |  | -1.7c |  |
| catchup | **all** | 185 | 84 | -$301.68 (-16.1%) | -2.0 | -1.3c | -3.6 |
| level | BTC | 55 | 30 | $30.46 (+5.5%) |  | -2.8c |  |
| level | ETH | 58 | 28 | $75.21 (+12.7%) |  | -1.1c |  |
| level | SOL | 56 | 24 | -$116.50 (-20.3%) |  | -2.0c |  |
| level | **all** | 169 | 82 | -$10.83 (-0.6%) | -0.1 | -1.9c | -3.9 |
| lastmin | BTC | 7 | 1 | -$62.62 (-86.2%) |  |  |  |
| lastmin | ETH | 5 | 1 | -$12.07 (-23.2%) |  |  |  |
| lastmin | SOL | 10 | 3 | -$43.59 (-42.1%) |  |  |  |
| lastmin | **all** | 22 | 5 | -$118.28 (-51.8%) | -1.9 |  |  |

Prices gone half a second later (do not count): catchup 56, level 50, lastmin 19.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 363 checks. Our level 0.1206, catch-up 0.1189, Kalshi 0.1196.
- ETH: 356 checks. Our level 0.1458, catch-up 0.1485, Kalshi 0.1469.
- SOL: 353 checks. Our level 0.1019, catch-up 0.0997, Kalshi 0.1011.

Index check: our copy of the target differed from Kalshi's by 0.0747 hundredths of a percent on average over 174 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
