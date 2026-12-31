# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T18:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 146 | 70 | -$166.34 (-11.3%) |  | -1.6c |  |
| catchup | ETH | 146 | 75 | $27.17 (+1.8%) |  | -0.8c |  |
| catchup | SOL | 145 | 63 | -$260.74 (-17.7%) |  | -1.9c |  |
| catchup | **all** | 437 | 208 | -$399.91 (-9.0%) | -1.6 | -1.5c | -4.9 |
| level | BTC | 132 | 60 | -$167.98 (-12.5%) |  | -2.5c |  |
| level | ETH | 137 | 61 | -$32.11 (-2.3%) |  | -1.8c |  |
| level | SOL | 133 | 50 | -$359.01 (-26.4%) |  | -1.5c |  |
| level | **all** | 402 | 171 | -$559.10 (-13.6%) | -2.0 | -2.0c | -6.3 |
| lastmin | BTC | 16 | 3 | -$109.22 (-65.3%) |  |  |  |
| lastmin | ETH | 15 | 2 | -$93.66 (-59.8%) |  |  |  |
| lastmin | SOL | 19 | 5 | -$48.79 (-24.8%) |  |  |  |
| lastmin | **all** | 50 | 10 | -$251.67 (-48.3%) | -2.7 |  |  |

Prices gone half a second later (do not count): catchup 130, level 124, lastmin 35.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 865 checks. Our level 0.1198, catch-up 0.1176, Kalshi 0.1175.
- ETH: 849 checks. Our level 0.1282, catch-up 0.1281, Kalshi 0.1279.
- SOL: 846 checks. Our level 0.1201, catch-up 0.1176, Kalshi 0.1181.

Index check: our copy of the target differed from Kalshi's by 0.0864 hundredths of a percent on average over 432 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
