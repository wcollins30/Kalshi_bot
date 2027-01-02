# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T02:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 273 | 121 | -$430.87 (-15.6%) |  | -1.2c |  |
| catchup | ETH | 272 | 132 | -$145.07 (-5.3%) |  | -1.0c |  |
| catchup | SOL | 272 | 123 | -$311.74 (-11.3%) |  | -1.7c |  |
| catchup | **all** | 817 | 376 | -$887.68 (-10.7%) | -2.8 | -1.3c | -6.2 |
| level | BTC | 256 | 119 | -$171.18 (-6.6%) |  | -2.1c |  |
| level | ETH | 256 | 117 | -$58.06 (-2.2%) |  | -2.0c |  |
| level | SOL | 258 | 96 | -$663.72 (-25.2%) |  | -1.3c |  |
| level | **all** | 770 | 332 | -$892.96 (-11.4%) | -2.1 | -1.9c | -7.5 |
| lastmin | BTC | 40 | 9 | -$216.25 (-52.2%) |  |  |  |
| lastmin | ETH | 36 | 11 | -$65.69 (-17.6%) |  |  |  |
| lastmin | SOL | 34 | 11 | -$77.69 (-22.2%) |  |  |  |
| lastmin | **all** | 110 | 31 | -$359.63 (-31.6%) | -2.4 |  |  |

Prices gone half a second later (do not count): catchup 230, level 222, lastmin 77.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1622 checks. Our level 0.1288, catch-up 0.1278, Kalshi 0.1276.
- ETH: 1591 checks. Our level 0.1255, catch-up 0.1262, Kalshi 0.1261.
- SOL: 1592 checks. Our level 0.1277, catch-up 0.1266, Kalshi 0.1270.

Index check: our copy of the target differed from Kalshi's by 0.0781 hundredths of a percent on average over 816 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
