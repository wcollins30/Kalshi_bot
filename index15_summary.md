# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T00:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 268 | 118 | -$434.09 (-16.0%) |  | -1.2c |  |
| catchup | ETH | 267 | 130 | -$127.92 (-4.7%) |  | -1.0c |  |
| catchup | SOL | 267 | 121 | -$302.46 (-11.2%) |  | -1.7c |  |
| catchup | **all** | 802 | 369 | -$864.47 (-10.6%) | -2.7 | -1.3c | -6.1 |
| level | BTC | 250 | 116 | -$196.20 (-7.7%) |  | -2.1c |  |
| level | ETH | 250 | 115 | -$62.45 (-2.5%) |  | -2.0c |  |
| level | SOL | 252 | 94 | -$664.34 (-25.8%) |  | -1.3c |  |
| level | **all** | 752 | 325 | -$922.99 (-12.0%) | -2.3 | -1.9c | -7.4 |
| lastmin | BTC | 40 | 9 | -$216.25 (-52.2%) |  |  |  |
| lastmin | ETH | 36 | 11 | -$65.69 (-17.6%) |  |  |  |
| lastmin | SOL | 34 | 11 | -$77.69 (-22.2%) |  |  |  |
| lastmin | **all** | 110 | 31 | -$359.63 (-31.6%) | -2.4 |  |  |

Prices gone half a second later (do not count): catchup 222, level 220, lastmin 77.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1588 checks. Our level 0.1286, catch-up 0.1276, Kalshi 0.1274.
- ETH: 1556 checks. Our level 0.1260, catch-up 0.1267, Kalshi 0.1267.
- SOL: 1557 checks. Our level 0.1280, catch-up 0.1269, Kalshi 0.1273.

Index check: our copy of the target differed from Kalshi's by 0.0778 hundredths of a percent on average over 798 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
