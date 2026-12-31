# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T23:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 168 | 80 | -$196.72 (-11.6%) |  | -1.6c |  |
| catchup | ETH | 168 | 86 | $4.27 (+0.3%) |  | -1.1c |  |
| catchup | SOL | 167 | 76 | -$243.58 (-14.4%) |  | -1.8c |  |
| catchup | **all** | 503 | 242 | -$436.03 (-8.6%) | -1.7 | -1.5c | -5.6 |
| level | BTC | 153 | 72 | -$135.02 (-8.7%) |  | -2.6c |  |
| level | ETH | 157 | 72 | -$9.89 (-0.6%) |  | -1.9c |  |
| level | SOL | 155 | 57 | -$419.85 (-26.5%) |  | -1.5c |  |
| level | **all** | 465 | 201 | -$564.76 (-11.9%) | -1.8 | -2.0c | -6.9 |
| lastmin | BTC | 22 | 4 | -$160.87 (-70.3%) |  |  |  |
| lastmin | ETH | 22 | 6 | -$14.43 (-6.3%) |  |  |  |
| lastmin | SOL | 23 | 8 | -$53.37 (-22.6%) |  |  |  |
| lastmin | **all** | 67 | 18 | -$228.67 (-33.0%) | -1.9 |  |  |

Prices gone half a second later (do not count): catchup 144, level 142, lastmin 45.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 993 checks. Our level 0.1253, catch-up 0.1234, Kalshi 0.1231.
- ETH: 977 checks. Our level 0.1297, catch-up 0.1303, Kalshi 0.1297.
- SOL: 975 checks. Our level 0.1201, catch-up 0.1176, Kalshi 0.1178.

Index check: our copy of the target differed from Kalshi's by 0.0831 hundredths of a percent on average over 498 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
