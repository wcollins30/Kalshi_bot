# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T13:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 40 | 15 | -$124.06 (-30.6%) |  | -0.5c |  |
| catchup | ETH | 41 | 17 | -$27.83 (-6.7%) |  | -1.4c |  |
| catchup | SOL | 41 | 20 | -$45.62 (-11.0%) |  | -1.8c |  |
| catchup | **all** | 122 | 52 | -$197.51 (-16.0%) | -1.5 | -1.3c | -2.6 |
| level | BTC | 35 | 15 | -$32.71 (-9.1%) |  | -2.1c |  |
| level | ETH | 36 | 15 | $28.92 (+7.9%) |  | -1.9c |  |
| level | SOL | 36 | 15 | -$49.42 (-13.4%) |  | -3.0c |  |
| level | **all** | 107 | 45 | -$53.21 (-4.9%) | -0.4 | -2.3c | -3.6 |
| lastmin | BTC | 4 | 1 | -$31.02 (-75.6%) |  |  |  |
| lastmin | ETH | 4 | 1 | -$1.70 (-4.1%) |  |  |  |
| lastmin | SOL | 7 | 2 | -$49.11 (-68.1%) |  |  |  |
| lastmin | **all** | 15 | 4 | -$81.83 (-52.9%) | -1.8 |  |  |

Prices gone half a second later (do not count): catchup 33, level 29, lastmin 13.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 233 checks. Our level 0.1229, catch-up 0.1192, Kalshi 0.1203.
- ETH: 230 checks. Our level 0.1670, catch-up 0.1681, Kalshi 0.1672.
- SOL: 225 checks. Our level 0.1058, catch-up 0.1012, Kalshi 0.1031.

Index check: our copy of the target differed from Kalshi's by 0.0712 hundredths of a percent on average over 108 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
