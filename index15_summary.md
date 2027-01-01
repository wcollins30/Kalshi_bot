# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T09:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 208 | 92 | -$369.34 (-17.5%) |  | -1.4c |  |
| catchup | ETH | 208 | 105 | -$26.73 (-1.3%) |  | -1.0c |  |
| catchup | SOL | 207 | 94 | -$213.61 (-10.2%) |  | -1.8c |  |
| catchup | **all** | 623 | 291 | -$609.68 (-9.7%) | -2.2 | -1.4c | -5.6 |
| level | BTC | 193 | 91 | -$166.63 (-8.5%) |  | -2.2c |  |
| level | ETH | 196 | 91 | -$40.66 (-2.0%) |  | -2.0c |  |
| level | SOL | 195 | 70 | -$570.26 (-28.6%) |  | -1.4c |  |
| level | **all** | 584 | 252 | -$777.55 (-13.1%) | -2.3 | -1.9c | -7.2 |
| lastmin | BTC | 36 | 8 | -$189.37 (-50.9%) |  |  |  |
| lastmin | ETH | 30 | 7 | -$86.69 (-27.8%) |  |  |  |
| lastmin | SOL | 28 | 11 | -$14.49 (-5.0%) |  |  |  |
| lastmin | **all** | 94 | 26 | -$290.55 (-29.9%) | -2.0 |  |  |

Prices gone half a second later (do not count): catchup 170, level 175, lastmin 66.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1233 checks. Our level 0.1312, catch-up 0.1296, Kalshi 0.1295.
- ETH: 1209 checks. Our level 0.1285, catch-up 0.1295, Kalshi 0.1290.
- SOL: 1211 checks. Our level 0.1272, catch-up 0.1250, Kalshi 0.1251.

Index check: our copy of the target differed from Kalshi's by 0.0762 hundredths of a percent on average over 618 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
