# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T01:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 174 | 82 | -$219.68 (-12.5%) |  | -1.5c |  |
| catchup | ETH | 174 | 89 | $2.28 (+0.1%) |  | -1.0c |  |
| catchup | SOL | 173 | 80 | -$197.75 (-11.3%) |  | -1.8c |  |
| catchup | **all** | 521 | 251 | -$415.15 (-7.9%) | -1.6 | -1.4c | -5.5 |
| level | BTC | 159 | 75 | -$125.63 (-7.8%) |  | -2.5c |  |
| level | ETH | 162 | 76 | $20.53 (+1.2%) |  | -1.8c |  |
| level | SOL | 161 | 60 | -$413.73 (-25.1%) |  | -1.4c |  |
| level | **all** | 482 | 211 | -$518.83 (-10.6%) | -1.7 | -2.0c | -6.9 |
| lastmin | BTC | 24 | 5 | -$119.10 (-47.8%) |  |  |  |
| lastmin | ETH | 23 | 6 | -$25.01 (-10.5%) |  |  |  |
| lastmin | SOL | 25 | 9 | -$28.97 (-11.3%) |  |  |  |
| lastmin | **all** | 72 | 20 | -$173.08 (-23.2%) | -1.3 |  |  |

Prices gone half a second later (do not count): catchup 148, level 146, lastmin 49.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1029 checks. Our level 0.1270, catch-up 0.1248, Kalshi 0.1246.
- ETH: 1011 checks. Our level 0.1283, catch-up 0.1289, Kalshi 0.1284.
- SOL: 1010 checks. Our level 0.1233, catch-up 0.1208, Kalshi 0.1211.

Index check: our copy of the target differed from Kalshi's by 0.0826 hundredths of a percent on average over 516 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
