# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T06:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 12 | 7 | $4.12 (+3.4%) |  | -0.4c |  |
| catchup | ETH | 13 | 5 | -$20.80 (-15.5%) |  | -1.6c |  |
| catchup | SOL | 13 | 7 | -$6.85 (-5.2%) |  | -1.3c |  |
| catchup | **all** | 38 | 19 | -$23.53 (-6.1%) | -0.3 | -1.1c | -1.5 |
| level | BTC | 11 | 5 | -$3.39 (-3.0%) |  | -0.7c |  |
| level | ETH | 9 | 3 | -$21.82 (-23.5%) |  | -3.7c |  |
| level | SOL | 10 | 3 | -$32.78 (-31.9%) |  | -5.0c |  |
| level | **all** | 30 | 11 | -$57.99 (-18.8%) | -0.8 | -2.0c | -1.5 |
| lastmin | BTC | 1 | 0 | -$10.59 (-100.0%) |  |  |  |
| lastmin | ETH | 1 | 0 | -$10.17 (-100.0%) |  |  |  |
| lastmin | SOL | 3 | 0 | -$31.61 (-100.0%) |  |  |  |
| lastmin | **all** | 5 | 0 | -$52.37 (-100.0%) | +0.0 |  |  |

Prices gone half a second later (do not count): catchup 12, level 6, lastmin 2.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 67 checks. Our level 0.0836, catch-up 0.0787, Kalshi 0.0786.
- ETH: 67 checks. Our level 0.0968, catch-up 0.0990, Kalshi 0.0998.
- SOL: 65 checks. Our level 0.1005, catch-up 0.0987, Kalshi 0.0984.

Index check: our copy of the target differed from Kalshi's by 0.0753 hundredths of a percent on average over 24 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
