# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T17:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 238 | 105 | -$386.91 (-16.0%) |  | -1.4c |  |
| catchup | ETH | 237 | 116 | -$90.70 (-3.8%) |  | -0.8c |  |
| catchup | SOL | 237 | 106 | -$305.27 (-12.7%) |  | -1.8c |  |
| catchup | **all** | 712 | 327 | -$782.88 (-10.9%) | -2.6 | -1.3c | -5.9 |
| level | BTC | 221 | 103 | -$194.17 (-8.6%) |  | -2.2c |  |
| level | ETH | 223 | 104 | -$17.51 (-0.8%) |  | -2.0c |  |
| level | SOL | 223 | 83 | -$607.58 (-26.7%) |  | -1.4c |  |
| level | **all** | 667 | 290 | -$819.26 (-12.1%) | -2.2 | -1.9c | -7.2 |
| lastmin | BTC | 39 | 9 | -$205.64 (-50.9%) |  |  |  |
| lastmin | ETH | 31 | 7 | -$96.75 (-30.1%) |  |  |  |
| lastmin | SOL | 30 | 11 | -$35.52 (-11.5%) |  |  |  |
| lastmin | **all** | 100 | 27 | -$337.91 (-32.7%) | -2.3 |  |  |

Prices gone half a second later (do not count): catchup 198, level 193, lastmin 70.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1412 checks. Our level 0.1282, catch-up 0.1268, Kalshi 0.1265.
- ETH: 1385 checks. Our level 0.1259, catch-up 0.1272, Kalshi 0.1269.
- SOL: 1385 checks. Our level 0.1267, catch-up 0.1251, Kalshi 0.1256.

Index check: our copy of the target differed from Kalshi's by 0.0733 hundredths of a percent on average over 708 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
