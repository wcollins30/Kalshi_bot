# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T17:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 58 | 26 | -$108.23 (-18.5%) |  | -1.2c |  |
| catchup | ETH | 58 | 24 | -$82.43 (-14.0%) |  | -1.2c |  |
| catchup | SOL | 58 | 27 | -$114.60 (-19.6%) |  | -1.7c |  |
| catchup | **all** | 174 | 77 | -$305.26 (-17.3%) | -2.0 | -1.3c | -3.5 |
| level | BTC | 53 | 28 | $12.31 (+2.3%) |  | -2.7c |  |
| level | ETH | 54 | 25 | $54.58 (+9.9%) |  | -1.3c |  |
| level | SOL | 53 | 22 | -$119.18 (-22.0%) |  | -2.0c |  |
| level | **all** | 160 | 75 | -$52.29 (-3.2%) | -0.3 | -2.0c | -3.8 |
| lastmin | BTC | 7 | 1 | -$62.62 (-86.2%) |  |  |  |
| lastmin | ETH | 5 | 1 | -$12.07 (-23.2%) |  |  |  |
| lastmin | SOL | 10 | 3 | -$43.59 (-42.1%) |  |  |  |
| lastmin | **all** | 22 | 5 | -$118.28 (-51.8%) | -1.9 |  |  |

Prices gone half a second later (do not count): catchup 51, level 46, lastmin 19.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 340 checks. Our level 0.1231, catch-up 0.1211, Kalshi 0.1219.
- ETH: 334 checks. Our level 0.1503, catch-up 0.1530, Kalshi 0.1514.
- SOL: 332 checks. Our level 0.1049, catch-up 0.1025, Kalshi 0.1040.

Index check: our copy of the target differed from Kalshi's by 0.0741 hundredths of a percent on average over 162 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
