# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T04:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 186 | 83 | -$315.50 (-16.7%) |  | -1.4c |  |
| catchup | ETH | 186 | 94 | $9.53 (+0.5%) |  | -0.9c |  |
| catchup | SOL | 185 | 87 | -$157.75 (-8.4%) |  | -1.7c |  |
| catchup | **all** | 557 | 264 | -$463.72 (-8.2%) | -1.7 | -1.3c | -5.3 |
| level | BTC | 171 | 81 | -$133.69 (-7.7%) |  | -2.4c |  |
| level | ETH | 174 | 80 | -$9.14 (-0.5%) |  | -2.0c |  |
| level | SOL | 173 | 64 | -$466.15 (-26.4%) |  | -1.3c |  |
| level | **all** | 518 | 225 | -$608.98 (-11.5%) | -1.9 | -1.9c | -6.9 |
| lastmin | BTC | 29 | 7 | -$127.85 (-42.6%) |  |  |  |
| lastmin | ETH | 26 | 6 | -$56.21 (-20.8%) |  |  |  |
| lastmin | SOL | 25 | 9 | -$28.97 (-11.3%) |  |  |  |
| lastmin | **all** | 80 | 22 | -$213.03 (-25.8%) | -1.5 |  |  |

Prices gone half a second later (do not count): catchup 154, level 159, lastmin 56.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1101 checks. Our level 0.1283, catch-up 0.1264, Kalshi 0.1262.
- ETH: 1081 checks. Our level 0.1311, catch-up 0.1318, Kalshi 0.1314.
- SOL: 1079 checks. Our level 0.1244, catch-up 0.1222, Kalshi 0.1224.

Index check: our copy of the target differed from Kalshi's by 0.0812 hundredths of a percent on average over 552 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
