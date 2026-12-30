# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T10:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 28 | 11 | -$90.67 (-32.1%) |  | -0.8c |  |
| catchup | ETH | 29 | 12 | -$47.51 (-16.1%) |  | -1.6c |  |
| catchup | SOL | 29 | 13 | -$60.44 (-20.6%) |  | -1.4c |  |
| catchup | **all** | 86 | 36 | -$198.62 (-22.8%) | -1.7 | -1.2c | -2.2 |
| level | BTC | 24 | 11 | -$13.63 (-5.5%) |  | -2.4c |  |
| level | ETH | 24 | 11 | $20.38 (+8.3%) |  | -1.9c |  |
| level | SOL | 25 | 9 | -$84.30 (-33.0%) |  | -3.3c |  |
| level | **all** | 73 | 31 | -$77.55 (-10.4%) | -0.7 | -2.1c | -3.0 |
| lastmin | BTC | 2 | 1 | -$9.83 (-49.6%) |  |  |  |
| lastmin | ETH | 4 | 1 | -$1.70 (-4.1%) |  |  |  |
| lastmin | SOL | 3 | 0 | -$31.61 (-100.0%) |  |  |  |
| lastmin | **all** | 9 | 2 | -$43.14 (-46.3%) | -1.0 |  |  |

Prices gone half a second later (do not count): catchup 27, level 14, lastmin 6.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 163 checks. Our level 0.0939, catch-up 0.0911, Kalshi 0.0913.
- ETH: 161 checks. Our level 0.1158, catch-up 0.1158, Kalshi 0.1157.
- SOL: 157 checks. Our level 0.0830, catch-up 0.0778, Kalshi 0.0775.

Index check: our copy of the target differed from Kalshi's by 0.0724 hundredths of a percent on average over 72 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
