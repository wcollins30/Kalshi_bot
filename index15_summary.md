# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T04:33 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 101 | 50 | -$105.15 (-10.3%) |  | -1.8c |  |
| catchup | ETH | 101 | 48 | -$54.18 (-5.3%) |  | -0.5c |  |
| catchup | SOL | 100 | 44 | -$215.06 (-21.3%) |  | -2.1c |  |
| catchup | **all** | 302 | 142 | -$374.39 (-12.3%) | -1.9 | -1.5c | -4.3 |
| level | BTC | 92 | 46 | -$56.60 (-6.1%) |  | -2.8c |  |
| level | ETH | 95 | 41 | -$30.75 (-3.2%) |  | -1.6c |  |
| level | SOL | 91 | 34 | -$272.85 (-29.3%) |  | -1.7c |  |
| level | **all** | 278 | 121 | -$360.20 (-12.7%) | -1.6 | -2.1c | -5.1 |
| lastmin | BTC | 12 | 2 | -$89.22 (-71.3%) |  |  |  |
| lastmin | ETH | 11 | 1 | -$75.24 (-65.3%) |  |  |  |
| lastmin | SOL | 14 | 3 | -$85.53 (-58.8%) |  |  |  |
| lastmin | **all** | 37 | 6 | -$249.99 (-64.8%) | -3.8 |  |  |

Prices gone half a second later (do not count): catchup 92, level 79, lastmin 29.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 595 checks. Our level 0.1290, catch-up 0.1265, Kalshi 0.1265.
- ETH: 584 checks. Our level 0.1381, catch-up 0.1388, Kalshi 0.1380.
- SOL: 584 checks. Our level 0.1160, catch-up 0.1131, Kalshi 0.1141.

Index check: our copy of the target differed from Kalshi's by 0.0752 hundredths of a percent on average over 294 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
