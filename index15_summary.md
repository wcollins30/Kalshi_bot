# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T01:47 UTC. Waiting for the read-only Kalshi key. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 0 | 0 | $0.00 |  |  |  |
| catchup | ETH | 0 | 0 | $0.00 |  |  |  |
| catchup | SOL | 0 | 0 | $0.00 |  |  |  |
| catchup | **all** | 0 | 0 | $0.00 |  |  |  |
| level | BTC | 0 | 0 | $0.00 |  |  |  |
| level | ETH | 0 | 0 | $0.00 |  |  |  |
| level | SOL | 0 | 0 | $0.00 |  |  |  |
| level | **all** | 0 | 0 | $0.00 |  |  |  |
| lastmin | BTC | 0 | 0 | $0.00 |  |  |  |
| lastmin | ETH | 0 | 0 | $0.00 |  |  |  |
| lastmin | SOL | 0 | 0 | $0.00 |  |  |  |
| lastmin | **all** | 0 | 0 | $0.00 |  |  |  |

Prices gone half a second later (do not count): catchup 0, level 0, lastmin 0.

## Odds compared with Kalshi's price (average miss, lower is better)

- None yet.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
