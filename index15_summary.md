# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T19:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 66 | 30 | -$121.80 (-18.3%) |  | -1.1c |  |
| catchup | ETH | 66 | 30 | -$51.04 (-7.6%) |  | -0.9c |  |
| catchup | SOL | 65 | 31 | -$109.64 (-16.7%) |  | -1.3c |  |
| catchup | **all** | 197 | 91 | -$282.48 (-14.2%) | -1.8 | -1.1c | -2.7 |
| level | BTC | 59 | 32 | $22.96 (+3.8%) |  | -2.8c |  |
| level | ETH | 62 | 29 | $62.70 (+9.9%) |  | -1.3c |  |
| level | SOL | 60 | 25 | -$131.20 (-21.4%) |  | -1.9c |  |
| level | **all** | 181 | 86 | -$45.54 (-2.5%) | -0.3 | -2.0c | -3.9 |
| lastmin | BTC | 9 | 2 | -$57.57 (-61.5%) |  |  |  |
| lastmin | ETH | 6 | 1 | -$22.52 (-36.0%) |  |  |  |
| lastmin | SOL | 11 | 3 | -$54.17 (-47.4%) |  |  |  |
| lastmin | **all** | 26 | 6 | -$134.26 (-49.7%) | -2.1 |  |  |

Prices gone half a second later (do not count): catchup 61, level 53, lastmin 22.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 387 checks. Our level 0.1243, catch-up 0.1223, Kalshi 0.1229.
- ETH: 379 checks. Our level 0.1440, catch-up 0.1461, Kalshi 0.1446.
- SOL: 376 checks. Our level 0.1025, catch-up 0.1000, Kalshi 0.1015.

Index check: our copy of the target differed from Kalshi's by 0.0734 hundredths of a percent on average over 186 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
