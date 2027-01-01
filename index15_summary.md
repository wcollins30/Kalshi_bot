# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T03:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 182 | 83 | -$275.27 (-14.9%) |  | -1.4c |  |
| catchup | ETH | 182 | 93 | $27.16 (+1.5%) |  | -0.9c |  |
| catchup | SOL | 181 | 84 | -$184.23 (-10.0%) |  | -1.7c |  |
| catchup | **all** | 545 | 260 | -$432.34 (-7.8%) | -1.6 | -1.4c | -5.3 |
| level | BTC | 167 | 79 | -$122.62 (-7.2%) |  | -2.5c |  |
| level | ETH | 170 | 78 | -$9.79 (-0.6%) |  | -2.0c |  |
| level | SOL | 169 | 64 | -$425.35 (-24.6%) |  | -1.3c |  |
| level | **all** | 506 | 221 | -$557.76 (-10.8%) | -1.7 | -2.0c | -7.0 |
| lastmin | BTC | 27 | 6 | -$124.28 (-44.5%) |  |  |  |
| lastmin | ETH | 25 | 6 | -$45.58 (-17.6%) |  |  |  |
| lastmin | SOL | 25 | 9 | -$28.97 (-11.3%) |  |  |  |
| lastmin | **all** | 77 | 21 | -$198.83 (-25.0%) | -1.4 |  |  |

Prices gone half a second later (do not count): catchup 153, level 152, lastmin 52.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1077 checks. Our level 0.1271, catch-up 0.1252, Kalshi 0.1249.
- ETH: 1058 checks. Our level 0.1300, catch-up 0.1308, Kalshi 0.1304.
- SOL: 1056 checks. Our level 0.1231, catch-up 0.1208, Kalshi 0.1212.

Index check: our copy of the target differed from Kalshi's by 0.0820 hundredths of a percent on average over 540 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
