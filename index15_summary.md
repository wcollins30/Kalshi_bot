# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T02:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 275 | 123 | -$414.01 (-14.9%) |  | -1.2c |  |
| catchup | ETH | 274 | 133 | -$141.99 (-5.1%) |  | -1.1c |  |
| catchup | SOL | 274 | 124 | -$306.40 (-11.0%) |  | -1.6c |  |
| catchup | **all** | 823 | 380 | -$862.40 (-10.3%) | -2.7 | -1.3c | -6.3 |
| level | BTC | 258 | 120 | -$177.60 (-6.8%) |  | -2.1c |  |
| level | ETH | 258 | 118 | -$35.86 (-1.4%) |  | -1.9c |  |
| level | SOL | 260 | 98 | -$596.27 (-22.4%) |  | -1.4c |  |
| level | **all** | 776 | 336 | -$809.73 (-10.2%) | -1.9 | -1.9c | -7.6 |
| lastmin | BTC | 40 | 9 | -$216.25 (-52.2%) |  |  |  |
| lastmin | ETH | 37 | 12 | -$0.18 (-0.0%) |  |  |  |
| lastmin | SOL | 34 | 11 | -$77.69 (-22.2%) |  |  |  |
| lastmin | **all** | 111 | 32 | -$294.12 (-25.6%) | -1.8 |  |  |

Prices gone half a second later (do not count): catchup 232, level 222, lastmin 78.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1634 checks. Our level 0.1296, catch-up 0.1286, Kalshi 0.1284.
- ETH: 1603 checks. Our level 0.1264, catch-up 0.1271, Kalshi 0.1270.
- SOL: 1604 checks. Our level 0.1295, catch-up 0.1286, Kalshi 0.1289.

Index check: our copy of the target differed from Kalshi's by 0.0784 hundredths of a percent on average over 822 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
