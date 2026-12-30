# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T07:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 18 | 8 | -$43.95 (-24.2%) |  | -0.7c |  |
| catchup | ETH | 19 | 8 | -$35.34 (-18.2%) |  | -0.5c |  |
| catchup | SOL | 19 | 8 | -$49.03 (-25.4%) |  | -2.2c |  |
| catchup | **all** | 56 | 24 | -$128.32 (-22.5%) | -1.4 | -1.1c | -1.9 |
| level | BTC | 16 | 7 | -$28.86 (-17.6%) |  | -1.1c |  |
| level | ETH | 15 | 6 | -$28.81 (-18.7%) |  | -0.7c |  |
| level | SOL | 16 | 5 | -$67.76 (-41.4%) |  | -4.2c |  |
| level | **all** | 47 | 18 | -$125.43 (-26.1%) | -1.5 | -1.5c | -1.5 |
| lastmin | BTC | 1 | 0 | -$10.59 (-100.0%) |  |  |  |
| lastmin | ETH | 2 | 1 | $19.30 (+93.2%) |  |  |  |
| lastmin | SOL | 3 | 0 | -$31.61 (-100.0%) |  |  |  |
| lastmin | **all** | 6 | 1 | -$22.90 (-36.4%) | +0.0 |  |  |

Prices gone half a second later (do not count): catchup 18, level 8, lastmin 3.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 103 checks. Our level 0.0697, catch-up 0.0670, Kalshi 0.0664.
- ETH: 102 checks. Our level 0.0915, catch-up 0.0927, Kalshi 0.0940.
- SOL: 100 checks. Our level 0.0866, catch-up 0.0833, Kalshi 0.0825.

Index check: our copy of the target differed from Kalshi's by 0.0645 hundredths of a percent on average over 42 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
