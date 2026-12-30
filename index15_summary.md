# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T20:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 68 | 31 | -$120.74 (-17.6%) |  | -1.1c |  |
| catchup | ETH | 68 | 31 | -$47.09 (-6.8%) |  | -0.9c |  |
| catchup | SOL | 67 | 33 | -$87.49 (-12.9%) |  | -1.4c |  |
| catchup | **all** | 203 | 95 | -$255.32 (-12.4%) | -1.6 | -1.1c | -2.9 |
| level | BTC | 61 | 33 | $23.98 (+3.9%) |  | -2.6c |  |
| level | ETH | 64 | 30 | $66.65 (+10.2%) |  | -1.4c |  |
| level | SOL | 62 | 25 | -$151.58 (-23.9%) |  | -1.9c |  |
| level | **all** | 187 | 88 | -$60.95 (-3.2%) | -0.3 | -1.9c | -3.9 |
| lastmin | BTC | 9 | 2 | -$57.57 (-61.5%) |  |  |  |
| lastmin | ETH | 6 | 1 | -$22.52 (-36.0%) |  |  |  |
| lastmin | SOL | 12 | 3 | -$64.32 (-51.7%) |  |  |  |
| lastmin | **all** | 27 | 6 | -$144.41 (-51.5%) | -2.3 |  |  |

Prices gone half a second later (do not count): catchup 62, level 54, lastmin 22.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 399 checks. Our level 0.1294, catch-up 0.1270, Kalshi 0.1276.
- ETH: 391 checks. Our level 0.1520, catch-up 0.1540, Kalshi 0.1523.
- SOL: 388 checks. Our level 0.1129, catch-up 0.1110, Kalshi 0.1123.

Index check: our copy of the target differed from Kalshi's by 0.0754 hundredths of a percent on average over 192 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
