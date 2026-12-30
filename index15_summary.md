# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T04:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 5 | 5 | $46.32 (+93.2%) |  | +0.7c |  |
| catchup | ETH | 5 | 2 | -$10.91 (-21.4%) |  | -0.4c |  |
| catchup | SOL | 5 | 3 | -$1.12 (-2.2%) |  | +1.6c |  |
| catchup | **all** | 15 | 10 | $34.29 (+22.8%) | +0.0 | +0.6c | +0.0 |
| level | BTC | 3 | 3 | $29.68 (+97.9%) |  | +2.5c |  |
| level | ETH | 3 | 0 | -$31.37 (-100.0%) |  | -4.2c |  |
| level | SOL | 4 | 0 | -$41.61 (-100.0%) |  | -4.8c |  |
| level | **all** | 10 | 3 | -$43.30 (-41.9%) | +0.0 | -0.3c | +0.0 |
| lastmin | BTC | 0 | 0 | $0.00 |  |  |  |
| lastmin | ETH | 0 | 0 | $0.00 |  |  |  |
| lastmin | SOL | 0 | 0 | $0.00 |  |  |  |
| lastmin | **all** | 0 | 0 | $0.00 |  |  |  |

Prices gone half a second later (do not count): catchup 6, level 1, lastmin 0.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 26 checks. Our level 0.0763, catch-up 0.0799, Kalshi 0.0780.
- ETH: 27 checks. Our level 0.0707, catch-up 0.0713, Kalshi 0.0693.
- SOL: 25 checks. Our level 0.0772, catch-up 0.0789, Kalshi 0.0717.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
