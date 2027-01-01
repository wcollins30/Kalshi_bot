# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T19:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 246 | 108 | -$385.21 (-15.4%) |  | -1.2c |  |
| catchup | ETH | 245 | 120 | -$94.41 (-3.8%) |  | -0.8c |  |
| catchup | SOL | 245 | 109 | -$331.18 (-13.3%) |  | -1.7c |  |
| catchup | **all** | 736 | 337 | -$810.80 (-10.9%) | -2.6 | -1.3c | -5.7 |
| level | BTC | 229 | 105 | -$233.11 (-10.0%) |  | -2.1c |  |
| level | ETH | 231 | 107 | -$33.86 (-1.4%) |  | -1.8c |  |
| level | SOL | 231 | 85 | -$639.72 (-27.1%) |  | -1.3c |  |
| level | **all** | 691 | 297 | -$906.69 (-12.9%) | -2.4 | -1.8c | -6.8 |
| lastmin | BTC | 39 | 9 | -$205.64 (-50.9%) |  |  |  |
| lastmin | ETH | 32 | 8 | -$87.78 (-26.5%) |  |  |  |
| lastmin | SOL | 33 | 11 | -$67.06 (-19.7%) |  |  |  |
| lastmin | **all** | 104 | 28 | -$360.48 (-33.5%) | -2.4 |  |  |

Prices gone half a second later (do not count): catchup 203, level 197, lastmin 73.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1460 checks. Our level 0.1298, catch-up 0.1283, Kalshi 0.1281.
- ETH: 1431 checks. Our level 0.1262, catch-up 0.1270, Kalshi 0.1268.
- SOL: 1432 checks. Our level 0.1266, catch-up 0.1251, Kalshi 0.1256.

Index check: our copy of the target differed from Kalshi's by 0.0743 hundredths of a percent on average over 732 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
