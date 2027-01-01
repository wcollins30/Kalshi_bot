# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T06:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 194 | 86 | -$347.76 (-17.7%) |  | -1.4c |  |
| catchup | ETH | 194 | 100 | $40.01 (+2.0%) |  | -0.8c |  |
| catchup | SOL | 193 | 91 | -$148.92 (-7.6%) |  | -1.8c |  |
| catchup | **all** | 581 | 277 | -$456.67 (-7.8%) | -1.7 | -1.3c | -5.3 |
| level | BTC | 179 | 84 | -$152.21 (-8.4%) |  | -2.3c |  |
| level | ETH | 182 | 85 | -$0.40 (-0.0%) |  | -1.9c |  |
| level | SOL | 181 | 66 | -$504.30 (-27.3%) |  | -1.3c |  |
| level | **all** | 542 | 235 | -$656.91 (-11.9%) | -2.0 | -1.9c | -6.9 |
| lastmin | BTC | 34 | 8 | -$168.07 (-47.9%) |  |  |  |
| lastmin | ETH | 27 | 7 | -$55.25 (-19.7%) |  |  |  |
| lastmin | SOL | 27 | 10 | -$37.10 (-13.4%) |  |  |  |
| lastmin | **all** | 88 | 25 | -$260.42 (-28.7%) | -1.8 |  |  |

Prices gone half a second later (do not count): catchup 159, level 164, lastmin 60.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1149 checks. Our level 0.1304, catch-up 0.1282, Kalshi 0.1280.
- ETH: 1127 checks. Our level 0.1319, catch-up 0.1327, Kalshi 0.1323.
- SOL: 1127 checks. Our level 0.1286, catch-up 0.1264, Kalshi 0.1267.

Index check: our copy of the target differed from Kalshi's by 0.0795 hundredths of a percent on average over 576 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
