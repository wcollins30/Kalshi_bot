# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T22:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 78 | 36 | -$112.05 (-14.2%) |  | -1.2c |  |
| catchup | ETH | 78 | 38 | -$4.63 (-0.6%) |  | -0.8c |  |
| catchup | SOL | 77 | 36 | -$126.84 (-16.3%) |  | -1.6c |  |
| catchup | **all** | 233 | 110 | -$243.52 (-10.3%) | -1.4 | -1.2c | -3.3 |
| level | BTC | 71 | 38 | $10.73 (+1.5%) |  | -2.7c |  |
| level | ETH | 73 | 33 | $40.80 (+5.5%) |  | -1.4c |  |
| level | SOL | 70 | 27 | -$196.40 (-27.5%) |  | -1.5c |  |
| level | **all** | 214 | 98 | -$144.87 (-6.6%) | -0.7 | -1.9c | -4.1 |
| lastmin | BTC | 9 | 2 | -$57.57 (-61.5%) |  |  |  |
| lastmin | ETH | 6 | 1 | -$22.52 (-36.0%) |  |  |  |
| lastmin | SOL | 12 | 3 | -$64.32 (-51.7%) |  |  |  |
| lastmin | **all** | 27 | 6 | -$144.41 (-51.5%) | -2.3 |  |  |

Prices gone half a second later (do not count): catchup 71, level 62, lastmin 22.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 456 checks. Our level 0.1342, catch-up 0.1312, Kalshi 0.1316.
- ETH: 448 checks. Our level 0.1504, catch-up 0.1520, Kalshi 0.1507.
- SOL: 442 checks. Our level 0.1118, catch-up 0.1090, Kalshi 0.1104.

Index check: our copy of the target differed from Kalshi's by 0.0774 hundredths of a percent on average over 222 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
