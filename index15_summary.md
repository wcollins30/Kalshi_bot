# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T03:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 279 | 124 | -$431.93 (-15.3%) |  | -1.3c |  |
| catchup | ETH | 278 | 136 | -$120.44 (-4.3%) |  | -1.1c |  |
| catchup | SOL | 278 | 125 | -$327.98 (-11.6%) |  | -1.6c |  |
| catchup | **all** | 835 | 385 | -$880.35 (-10.4%) | -2.7 | -1.3c | -6.4 |
| level | BTC | 262 | 120 | -$217.72 (-8.2%) |  | -2.1c |  |
| level | ETH | 262 | 119 | -$53.25 (-2.0%) |  | -1.9c |  |
| level | SOL | 263 | 99 | -$466.15 (-17.3%) |  | -1.3c |  |
| level | **all** | 787 | 338 | -$737.12 (-9.2%) | -1.7 | -1.8c | -7.5 |
| lastmin | BTC | 42 | 9 | -$237.24 (-54.5%) |  |  |  |
| lastmin | ETH | 38 | 12 | -$10.76 (-2.7%) |  |  |  |
| lastmin | SOL | 35 | 12 | -$12.18 (-3.4%) |  |  |  |
| lastmin | **all** | 115 | 33 | -$260.18 (-21.9%) | -1.5 |  |  |

Prices gone half a second later (do not count): catchup 234, level 225, lastmin 80.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1658 checks. Our level 0.1309, catch-up 0.1299, Kalshi 0.1296.
- ETH: 1627 checks. Our level 0.1276, catch-up 0.1283, Kalshi 0.1282.
- SOL: 1628 checks. Our level 0.1316, catch-up 0.1307, Kalshi 0.1310.

Index check: our copy of the target differed from Kalshi's by 0.0790 hundredths of a percent on average over 834 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
