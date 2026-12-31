# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T16:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 140 | 70 | -$104.60 (-7.4%) |  | -1.8c |  |
| catchup | ETH | 140 | 72 | $26.39 (+1.9%) |  | -0.9c |  |
| catchup | SOL | 139 | 60 | -$252.80 (-17.9%) |  | -2.0c |  |
| catchup | **all** | 419 | 202 | -$331.01 (-7.8%) | -1.4 | -1.6c | -5.2 |
| level | BTC | 126 | 59 | -$160.45 (-12.5%) |  | -2.6c |  |
| level | ETH | 131 | 58 | -$40.70 (-3.0%) |  | -1.9c |  |
| level | SOL | 127 | 48 | -$346.44 (-26.6%) |  | -1.4c |  |
| level | **all** | 384 | 165 | -$547.59 (-14.0%) | -2.0 | -2.0c | -6.2 |
| lastmin | BTC | 14 | 2 | -$110.39 (-75.4%) |  |  |  |
| lastmin | ETH | 12 | 1 | -$85.66 (-68.2%) |  |  |  |
| lastmin | SOL | 17 | 5 | -$27.70 (-15.8%) |  |  |  |
| lastmin | **all** | 43 | 8 | -$223.75 (-50.0%) | -2.4 |  |  |

Prices gone half a second later (do not count): catchup 126, level 116, lastmin 34.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 829 checks. Our level 0.1194, catch-up 0.1173, Kalshi 0.1171.
- ETH: 813 checks. Our level 0.1277, catch-up 0.1278, Kalshi 0.1275.
- SOL: 810 checks. Our level 0.1190, catch-up 0.1166, Kalshi 0.1173.

Index check: our copy of the target differed from Kalshi's by 0.0853 hundredths of a percent on average over 414 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
