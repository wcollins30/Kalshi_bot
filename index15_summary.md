# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T23:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 264 | 118 | -$393.99 (-14.7%) |  | -1.2c |  |
| catchup | ETH | 263 | 129 | -$108.58 (-4.1%) |  | -0.9c |  |
| catchup | SOL | 263 | 118 | -$333.29 (-12.5%) |  | -1.7c |  |
| catchup | **all** | 790 | 365 | -$835.86 (-10.4%) | -2.6 | -1.3c | -6.1 |
| level | BTC | 247 | 115 | -$199.02 (-7.9%) |  | -2.1c |  |
| level | ETH | 247 | 114 | -$86.23 (-3.4%) |  | -2.0c |  |
| level | SOL | 248 | 93 | -$655.83 (-25.9%) |  | -1.4c |  |
| level | **all** | 742 | 322 | -$941.08 (-12.5%) | -2.4 | -1.9c | -7.3 |
| lastmin | BTC | 40 | 9 | -$216.25 (-52.2%) |  |  |  |
| lastmin | ETH | 35 | 10 | -$78.40 (-21.6%) |  |  |  |
| lastmin | SOL | 34 | 11 | -$77.69 (-22.2%) |  |  |  |
| lastmin | **all** | 109 | 30 | -$372.34 (-33.0%) | -2.5 |  |  |

Prices gone half a second later (do not count): catchup 218, level 216, lastmin 76.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1565 checks. Our level 0.1292, catch-up 0.1282, Kalshi 0.1280.
- ETH: 1533 checks. Our level 0.1249, catch-up 0.1257, Kalshi 0.1256.
- SOL: 1534 checks. Our level 0.1282, catch-up 0.1272, Kalshi 0.1277.

Index check: our copy of the target differed from Kalshi's by 0.0756 hundredths of a percent on average over 786 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
