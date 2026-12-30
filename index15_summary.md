# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T10:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 30 | 11 | -$111.23 (-36.7%) |  | -0.2c |  |
| catchup | ETH | 31 | 13 | -$40.73 (-12.9%) |  | -1.6c |  |
| catchup | SOL | 31 | 15 | -$29.98 (-9.5%) |  | -1.2c |  |
| catchup | **all** | 92 | 39 | -$181.94 (-19.5%) | -1.5 | -1.0c | -1.7 |
| level | BTC | 26 | 13 | $9.02 (+3.4%) |  | -1.9c |  |
| level | ETH | 26 | 11 | $0.28 (+0.1%) |  | -2.0c |  |
| level | SOL | 27 | 10 | -$81.94 (-29.7%) |  | -3.3c |  |
| level | **all** | 79 | 34 | -$72.64 (-9.0%) | -0.6 | -2.0c | -3.0 |
| lastmin | BTC | 2 | 1 | -$9.83 (-49.6%) |  |  |  |
| lastmin | ETH | 4 | 1 | -$1.70 (-4.1%) |  |  |  |
| lastmin | SOL | 4 | 1 | -$30.17 (-73.3%) |  |  |  |
| lastmin | **all** | 10 | 3 | -$41.70 (-40.6%) | -1.0 |  |  |

Prices gone half a second later (do not count): catchup 28, level 15, lastmin 8.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 175 checks. Our level 0.0960, catch-up 0.0936, Kalshi 0.0933.
- ETH: 173 checks. Our level 0.1208, catch-up 0.1211, Kalshi 0.1207.
- SOL: 169 checks. Our level 0.0860, catch-up 0.0804, Kalshi 0.0811.

Index check: our copy of the target differed from Kalshi's by 0.0697 hundredths of a percent on average over 78 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
