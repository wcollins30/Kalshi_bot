# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T03:13 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 1 | 1 | $24.70 (+239.8%) |  | +6.1c |  |
| catchup | ETH | 1 | 1 | $9.85 (+97.0%) |  | +3.8c |  |
| catchup | SOL | 1 | 0 | -$10.25 (-100.0%) |  | +6.8c |  |
| catchup | **all** | 3 | 2 | $24.30 (+79.2%) | +0.0 | +5.5c | +0.0 |
| level | BTC | 1 | 1 | $18.68 (+181.0%) |  | +1.9c |  |
| level | ETH | 1 | 0 | -$10.37 (-100.0%) |  | -11.8c |  |
| level | SOL | 1 | 0 | -$10.42 (-100.0%) |  | -19.2c |  |
| level | **all** | 3 | 1 | -$2.11 (-6.8%) | +0.0 | -9.7c | +0.0 |
| lastmin | BTC | 0 | 0 | $0.00 |  |  |  |
| lastmin | ETH | 0 | 0 | $0.00 |  |  |  |
| lastmin | SOL | 0 | 0 | $0.00 |  |  |  |
| lastmin | **all** | 0 | 0 | $0.00 |  |  |  |

Prices gone half a second later (do not count): catchup 2, level 1, lastmin 0.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 3 checks. Our level 0.1409, catch-up 0.1593, Kalshi 0.1578.
- ETH: 3 checks. Our level 0.0930, catch-up 0.0861, Kalshi 0.0884.
- SOL: 3 checks. Our level 0.0801, catch-up 0.0834, Kalshi 0.0631.

Index check: our copy of the target differed from Kalshi's by 0.0342 hundredths of a percent on average over 6 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
