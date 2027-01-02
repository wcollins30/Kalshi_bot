# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T00:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 266 | 118 | -$413.64 (-15.3%) |  | -1.2c |  |
| catchup | ETH | 265 | 130 | -$108.01 (-4.0%) |  | -1.0c |  |
| catchup | SOL | 265 | 120 | -$295.84 (-11.0%) |  | -1.7c |  |
| catchup | **all** | 796 | 368 | -$817.49 (-10.1%) | -2.6 | -1.3c | -6.1 |
| level | BTC | 249 | 115 | -$219.84 (-8.7%) |  | -2.1c |  |
| level | ETH | 249 | 114 | -$106.98 (-4.2%) |  | -2.0c |  |
| level | SOL | 250 | 93 | -$676.37 (-26.5%) |  | -1.3c |  |
| level | **all** | 748 | 322 | -$1,003.19 (-13.2%) | -2.6 | -1.9c | -7.4 |
| lastmin | BTC | 40 | 9 | -$216.25 (-52.2%) |  |  |  |
| lastmin | ETH | 35 | 10 | -$78.40 (-21.6%) |  |  |  |
| lastmin | SOL | 34 | 11 | -$77.69 (-22.2%) |  |  |  |
| lastmin | **all** | 109 | 30 | -$372.34 (-33.0%) | -2.5 |  |  |

Prices gone half a second later (do not count): catchup 221, level 219, lastmin 76.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1577 checks. Our level 0.1288, catch-up 0.1276, Kalshi 0.1274.
- ETH: 1545 checks. Our level 0.1256, catch-up 0.1261, Kalshi 0.1260.
- SOL: 1546 checks. Our level 0.1283, catch-up 0.1272, Kalshi 0.1276.

Index check: our copy of the target differed from Kalshi's by 0.0756 hundredths of a percent on average over 792 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
