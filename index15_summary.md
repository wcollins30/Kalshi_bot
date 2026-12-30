# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T13:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 42 | 16 | -$128.15 (-30.1%) |  | -0.7c |  |
| catchup | ETH | 43 | 17 | -$48.59 (-11.1%) |  | -1.5c |  |
| catchup | SOL | 43 | 21 | -$52.60 (-12.1%) |  | -1.9c |  |
| catchup | **all** | 128 | 54 | -$229.34 (-17.7%) | -1.7 | -1.3c | -2.9 |
| level | BTC | 37 | 17 | -$23.42 (-6.2%) |  | -1.9c |  |
| level | ETH | 38 | 16 | $20.70 (+5.3%) |  | -2.0c |  |
| level | SOL | 38 | 16 | -$55.68 (-14.3%) |  | -2.6c |  |
| level | **all** | 113 | 49 | -$58.40 (-5.1%) | -0.4 | -2.1c | -3.5 |
| lastmin | BTC | 4 | 1 | -$31.02 (-75.6%) |  |  |  |
| lastmin | ETH | 4 | 1 | -$1.70 (-4.1%) |  |  |  |
| lastmin | SOL | 8 | 3 | -$22.62 (-27.4%) |  |  |  |
| lastmin | **all** | 16 | 5 | -$55.34 (-33.5%) | -1.0 |  |  |

Prices gone half a second later (do not count): catchup 34, level 29, lastmin 14.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 245 checks. Our level 0.1187, catch-up 0.1155, Kalshi 0.1167.
- ETH: 242 checks. Our level 0.1612, catch-up 0.1627, Kalshi 0.1618.
- SOL: 237 checks. Our level 0.1045, catch-up 0.1003, Kalshi 0.1031.

Index check: our copy of the target differed from Kalshi's by 0.0708 hundredths of a percent on average over 114 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
