# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T21:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 74 | 35 | -$90.28 (-12.1%) |  | -1.1c |  |
| catchup | ETH | 74 | 35 | -$33.03 (-4.4%) |  | -0.8c |  |
| catchup | SOL | 73 | 35 | -$103.55 (-14.0%) |  | -1.4c |  |
| catchup | **all** | 221 | 105 | -$226.86 (-10.1%) | -1.3 | -1.1c | -3.0 |
| level | BTC | 67 | 37 | $39.38 (+5.8%) |  | -2.5c |  |
| level | ETH | 70 | 33 | $71.77 (+10.0%) |  | -1.4c |  |
| level | SOL | 66 | 26 | -$170.42 (-25.3%) |  | -1.7c |  |
| level | **all** | 203 | 96 | -$59.27 (-2.9%) | -0.3 | -1.9c | -3.9 |
| lastmin | BTC | 9 | 2 | -$57.57 (-61.5%) |  |  |  |
| lastmin | ETH | 6 | 1 | -$22.52 (-36.0%) |  |  |  |
| lastmin | SOL | 12 | 3 | -$64.32 (-51.7%) |  |  |  |
| lastmin | **all** | 27 | 6 | -$144.41 (-51.5%) | -2.3 |  |  |

Prices gone half a second later (do not count): catchup 65, level 59, lastmin 22.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 434 checks. Our level 0.1356, catch-up 0.1332, Kalshi 0.1336.
- ETH: 427 checks. Our level 0.1538, catch-up 0.1562, Kalshi 0.1549.
- SOL: 422 checks. Our level 0.1111, catch-up 0.1089, Kalshi 0.1103.

Index check: our copy of the target differed from Kalshi's by 0.0728 hundredths of a percent on average over 210 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
