# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T01:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 271 | 120 | -$430.37 (-15.7%) |  | -1.2c |  |
| catchup | ETH | 270 | 131 | -$142.10 (-5.2%) |  | -1.1c |  |
| catchup | SOL | 270 | 123 | -$291.34 (-10.6%) |  | -1.7c |  |
| catchup | **all** | 811 | 374 | -$863.81 (-10.5%) | -2.7 | -1.3c | -6.3 |
| level | BTC | 254 | 118 | -$173.70 (-6.7%) |  | -2.1c |  |
| level | ETH | 254 | 116 | -$64.26 (-2.5%) |  | -2.0c |  |
| level | SOL | 256 | 95 | -$672.95 (-25.7%) |  | -1.3c |  |
| level | **all** | 764 | 329 | -$910.91 (-11.7%) | -2.2 | -1.9c | -7.5 |
| lastmin | BTC | 40 | 9 | -$216.25 (-52.2%) |  |  |  |
| lastmin | ETH | 36 | 11 | -$65.69 (-17.6%) |  |  |  |
| lastmin | SOL | 34 | 11 | -$77.69 (-22.2%) |  |  |  |
| lastmin | **all** | 110 | 31 | -$359.63 (-31.6%) | -2.4 |  |  |

Prices gone half a second later (do not count): catchup 229, level 221, lastmin 77.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1610 checks. Our level 0.1289, catch-up 0.1279, Kalshi 0.1277.
- ETH: 1579 checks. Our level 0.1256, catch-up 0.1264, Kalshi 0.1264.
- SOL: 1580 checks. Our level 0.1277, catch-up 0.1266, Kalshi 0.1270.

Index check: our copy of the target differed from Kalshi's by 0.0783 hundredths of a percent on average over 810 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
