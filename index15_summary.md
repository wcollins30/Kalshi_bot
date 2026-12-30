# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T20:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 70 | 33 | -$97.34 (-13.8%) |  | -1.3c |  |
| catchup | ETH | 70 | 32 | -$48.35 (-6.8%) |  | -0.8c |  |
| catchup | SOL | 69 | 33 | -$107.47 (-15.4%) |  | -1.3c |  |
| catchup | **all** | 209 | 98 | -$253.16 (-12.0%) | -1.5 | -1.1c | -3.0 |
| level | BTC | 63 | 35 | $50.67 (+7.9%) |  | -2.6c |  |
| level | ETH | 66 | 31 | $59.47 (+8.8%) |  | -1.5c |  |
| level | SOL | 63 | 25 | -$161.75 (-25.1%) |  | -1.8c |  |
| level | **all** | 192 | 91 | -$51.61 (-2.6%) | -0.3 | -2.0c | -4.0 |
| lastmin | BTC | 9 | 2 | -$57.57 (-61.5%) |  |  |  |
| lastmin | ETH | 6 | 1 | -$22.52 (-36.0%) |  |  |  |
| lastmin | SOL | 12 | 3 | -$64.32 (-51.7%) |  |  |  |
| lastmin | **all** | 27 | 6 | -$144.41 (-51.5%) | -2.3 |  |  |

Prices gone half a second later (do not count): catchup 62, level 56, lastmin 22.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 411 checks. Our level 0.1316, catch-up 0.1291, Kalshi 0.1295.
- ETH: 403 checks. Our level 0.1500, catch-up 0.1520, Kalshi 0.1504.
- SOL: 400 checks. Our level 0.1114, catch-up 0.1094, Kalshi 0.1108.

Index check: our copy of the target differed from Kalshi's by 0.0747 hundredths of a percent on average over 198 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
