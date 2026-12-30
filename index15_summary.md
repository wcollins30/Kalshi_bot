# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T15:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 48 | 21 | -$110.53 (-22.8%) |  | -0.9c |  |
| catchup | ETH | 49 | 20 | -$63.88 (-12.8%) |  | -1.4c |  |
| catchup | SOL | 49 | 24 | -$71.92 (-14.6%) |  | -1.9c |  |
| catchup | **all** | 146 | 65 | -$246.33 (-16.7%) | -1.8 | -1.4c | -3.2 |
| level | BTC | 43 | 21 | -$26.98 (-6.2%) |  | -1.9c |  |
| level | ETH | 44 | 21 | $49.12 (+11.0%) |  | -1.8c |  |
| level | SOL | 44 | 20 | -$61.53 (-13.7%) |  | -2.4c |  |
| level | **all** | 131 | 62 | -$39.39 (-3.0%) | -0.3 | -2.0c | -3.5 |
| lastmin | BTC | 5 | 1 | -$41.46 (-80.6%) |  |  |  |
| lastmin | ETH | 4 | 1 | -$1.70 (-4.1%) |  |  |  |
| lastmin | SOL | 9 | 3 | -$33.07 (-35.5%) |  |  |  |
| lastmin | **all** | 18 | 5 | -$76.23 (-40.9%) | -1.3 |  |  |

Prices gone half a second later (do not count): catchup 40, level 34, lastmin 15.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 281 checks. Our level 0.1125, catch-up 0.1105, Kalshi 0.1115.
- ETH: 276 checks. Our level 0.1517, catch-up 0.1538, Kalshi 0.1529.
- SOL: 273 checks. Our level 0.0999, catch-up 0.0969, Kalshi 0.0992.

Index check: our copy of the target differed from Kalshi's by 0.0715 hundredths of a percent on average over 132 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
