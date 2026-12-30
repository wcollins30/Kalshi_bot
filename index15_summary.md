# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T04:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 7 | 5 | $25.74 (+36.6%) |  | +0.2c |  |
| catchup | ETH | 7 | 2 | -$31.43 (-44.0%) |  | -0.3c |  |
| catchup | SOL | 7 | 3 | -$21.59 (-30.6%) |  | -0.1c |  |
| catchup | **all** | 21 | 10 | -$27.28 (-12.9%) | -0.4 | -0.1c | -0.1 |
| level | BTC | 5 | 4 | $30.99 (+60.8%) |  | +1.5c |  |
| level | ETH | 5 | 1 | -$32.79 (-63.3%) |  | -3.6c |  |
| level | SOL | 6 | 1 | -$45.69 (-74.1%) |  | -5.2c |  |
| level | **all** | 16 | 6 | -$47.49 (-28.9%) | -0.9 | -1.1c | -0.4 |
| lastmin | BTC | 0 | 0 | $0.00 |  |  |  |
| lastmin | ETH | 0 | 0 | $0.00 |  |  |  |
| lastmin | SOL | 0 | 0 | $0.00 |  |  |  |
| lastmin | **all** | 0 | 0 | $0.00 |  |  |  |

Prices gone half a second later (do not count): catchup 7, level 1, lastmin 0.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 32 checks. Our level 0.0661, catch-up 0.0667, Kalshi 0.0651.
- ETH: 33 checks. Our level 0.0633, catch-up 0.0608, Kalshi 0.0589.
- SOL: 31 checks. Our level 0.0667, catch-up 0.0654, Kalshi 0.0596.

Index check: our copy of the target differed from Kalshi's by 0.1156 hundredths of a percent on average over 6 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
