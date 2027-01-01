# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T01:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 176 | 82 | -$240.38 (-13.5%) |  | -1.6c |  |
| catchup | ETH | 176 | 90 | $0.93 (+0.1%) |  | -0.8c |  |
| catchup | SOL | 175 | 82 | -$167.18 (-9.4%) |  | -1.7c |  |
| catchup | **all** | 527 | 254 | -$406.63 (-7.6%) | -1.6 | -1.4c | -5.3 |
| level | BTC | 161 | 76 | -$133.19 (-8.1%) |  | -2.7c |  |
| level | ETH | 164 | 77 | $14.68 (+0.9%) |  | -2.0c |  |
| level | SOL | 163 | 61 | -$420.15 (-25.2%) |  | -1.2c |  |
| level | **all** | 488 | 214 | -$538.66 (-10.8%) | -1.7 | -2.0c | -7.0 |
| lastmin | BTC | 26 | 5 | -$139.11 (-51.7%) |  |  |  |
| lastmin | ETH | 24 | 6 | -$35.18 (-14.1%) |  |  |  |
| lastmin | SOL | 25 | 9 | -$28.97 (-11.3%) |  |  |  |
| lastmin | **all** | 75 | 20 | -$203.26 (-26.2%) | -1.5 |  |  |

Prices gone half a second later (do not count): catchup 149, level 149, lastmin 51.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1041 checks. Our level 0.1271, catch-up 0.1250, Kalshi 0.1247.
- ETH: 1023 checks. Our level 0.1277, catch-up 0.1283, Kalshi 0.1279.
- SOL: 1021 checks. Our level 0.1243, catch-up 0.1219, Kalshi 0.1221.

Index check: our copy of the target differed from Kalshi's by 0.0827 hundredths of a percent on average over 522 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
