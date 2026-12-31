# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T17:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 142 | 70 | -$124.89 (-8.7%) |  | -1.7c |  |
| catchup | ETH | 142 | 72 | $6.54 (+0.5%) |  | -0.8c |  |
| catchup | SOL | 141 | 62 | -$236.87 (-16.6%) |  | -2.0c |  |
| catchup | **all** | 425 | 204 | -$355.22 (-8.3%) | -1.5 | -1.5c | -4.9 |
| level | BTC | 128 | 60 | -$126.32 (-9.7%) |  | -2.6c |  |
| level | ETH | 133 | 60 | -$17.73 (-1.3%) |  | -1.9c |  |
| level | SOL | 129 | 49 | -$334.66 (-25.3%) |  | -1.5c |  |
| level | **all** | 390 | 169 | -$478.71 (-12.0%) | -1.7 | -2.0c | -6.3 |
| lastmin | BTC | 14 | 2 | -$110.39 (-75.4%) |  |  |  |
| lastmin | ETH | 14 | 2 | -$83.12 (-56.9%) |  |  |  |
| lastmin | SOL | 18 | 5 | -$38.34 (-20.6%) |  |  |  |
| lastmin | **all** | 46 | 9 | -$231.85 (-48.4%) | -2.4 |  |  |

Prices gone half a second later (do not count): catchup 128, level 118, lastmin 34.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 841 checks. Our level 0.1203, catch-up 0.1182, Kalshi 0.1180.
- ETH: 825 checks. Our level 0.1288, catch-up 0.1290, Kalshi 0.1288.
- SOL: 822 checks. Our level 0.1210, catch-up 0.1186, Kalshi 0.1190.

Index check: our copy of the target differed from Kalshi's by 0.0857 hundredths of a percent on average over 420 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
