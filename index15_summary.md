# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T02:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 180 | 83 | -$254.95 (-14.0%) |  | -1.4c |  |
| catchup | ETH | 180 | 91 | $4.80 (+0.3%) |  | -0.9c |  |
| catchup | SOL | 179 | 82 | -$208.08 (-11.5%) |  | -1.7c |  |
| catchup | **all** | 539 | 256 | -$458.23 (-8.4%) | -1.7 | -1.4c | -5.2 |
| level | BTC | 165 | 78 | -$134.76 (-8.0%) |  | -2.5c |  |
| level | ETH | 168 | 77 | -$26.33 (-1.5%) |  | -2.1c |  |
| level | SOL | 167 | 62 | -$447.19 (-26.2%) |  | -1.3c |  |
| level | **all** | 500 | 217 | -$608.28 (-11.9%) | -1.9 | -2.0c | -7.0 |
| lastmin | BTC | 27 | 6 | -$124.28 (-44.5%) |  |  |  |
| lastmin | ETH | 24 | 6 | -$35.18 (-14.1%) |  |  |  |
| lastmin | SOL | 25 | 9 | -$28.97 (-11.3%) |  |  |  |
| lastmin | **all** | 76 | 21 | -$188.43 (-24.0%) | -1.3 |  |  |

Prices gone half a second later (do not count): catchup 151, level 151, lastmin 52.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1065 checks. Our level 0.1275, catch-up 0.1256, Kalshi 0.1253.
- ETH: 1047 checks. Our level 0.1282, catch-up 0.1290, Kalshi 0.1284.
- SOL: 1045 checks. Our level 0.1231, catch-up 0.1207, Kalshi 0.1211.

Index check: our copy of the target differed from Kalshi's by 0.0822 hundredths of a percent on average over 534 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
