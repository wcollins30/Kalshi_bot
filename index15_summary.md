# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T12:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 38 | 15 | -$103.68 (-27.0%) |  | -0.6c |  |
| catchup | ETH | 39 | 16 | -$53.99 (-13.6%) |  | -1.3c |  |
| catchup | SOL | 39 | 19 | -$42.75 (-10.8%) |  | -1.6c |  |
| catchup | **all** | 116 | 50 | -$200.42 (-17.1%) | -1.5 | -1.2c | -2.3 |
| level | BTC | 33 | 15 | -$12.37 (-3.7%) |  | -2.4c |  |
| level | ETH | 34 | 14 | $9.62 (+2.8%) |  | -2.0c |  |
| level | SOL | 34 | 13 | -$92.75 (-26.7%) |  | -3.1c |  |
| level | **all** | 101 | 42 | -$95.50 (-9.2%) | -0.7 | -2.4c | -3.6 |
| lastmin | BTC | 3 | 1 | -$20.37 (-67.1%) |  |  |  |
| lastmin | ETH | 4 | 1 | -$1.70 (-4.1%) |  |  |  |
| lastmin | SOL | 7 | 2 | -$49.11 (-68.1%) |  |  |  |
| lastmin | **all** | 14 | 4 | -$71.18 (-49.4%) | -1.5 |  |  |

Prices gone half a second later (do not count): catchup 31, level 24, lastmin 13.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 221 checks. Our level 0.1171, catch-up 0.1139, Kalshi 0.1146.
- ETH: 218 checks. Our level 0.1621, catch-up 0.1636, Kalshi 0.1628.
- SOL: 213 checks. Our level 0.0984, catch-up 0.0943, Kalshi 0.0952.

Index check: our copy of the target differed from Kalshi's by 0.0728 hundredths of a percent on average over 102 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
