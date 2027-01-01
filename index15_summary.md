# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T23:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 262 | 117 | -$393.47 (-14.8%) |  | -1.3c |  |
| catchup | ETH | 261 | 129 | -$88.10 (-3.3%) |  | -0.9c |  |
| catchup | SOL | 261 | 117 | -$326.45 (-12.3%) |  | -1.7c |  |
| catchup | **all** | 784 | 363 | -$808.02 (-10.2%) | -2.5 | -1.3c | -6.1 |
| level | BTC | 245 | 114 | -$194.21 (-7.8%) |  | -2.1c |  |
| level | ETH | 246 | 113 | -$92.36 (-3.7%) |  | -2.0c |  |
| level | SOL | 246 | 92 | -$648.72 (-25.8%) |  | -1.3c |  |
| level | **all** | 737 | 319 | -$935.29 (-12.5%) | -2.4 | -1.9c | -7.3 |
| lastmin | BTC | 40 | 9 | -$216.25 (-52.2%) |  |  |  |
| lastmin | ETH | 35 | 10 | -$78.40 (-21.6%) |  |  |  |
| lastmin | SOL | 34 | 11 | -$77.69 (-22.2%) |  |  |  |
| lastmin | **all** | 109 | 30 | -$372.34 (-33.0%) | -2.5 |  |  |

Prices gone half a second later (do not count): catchup 215, level 212, lastmin 76.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1553 checks. Our level 0.1286, catch-up 0.1273, Kalshi 0.1271.
- ETH: 1521 checks. Our level 0.1247, catch-up 0.1252, Kalshi 0.1252.
- SOL: 1522 checks. Our level 0.1271, catch-up 0.1259, Kalshi 0.1264.

Index check: our copy of the target differed from Kalshi's by 0.0749 hundredths of a percent on average over 780 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
