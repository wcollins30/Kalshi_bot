# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T02:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 178 | 82 | -$261.16 (-14.5%) |  | -1.5c |  |
| catchup | ETH | 178 | 90 | -$19.90 (-1.1%) |  | -0.9c |  |
| catchup | SOL | 177 | 82 | -$188.11 (-10.5%) |  | -1.7c |  |
| catchup | **all** | 533 | 254 | -$469.17 (-8.7%) | -1.8 | -1.3c | -5.2 |
| level | BTC | 163 | 77 | -$141.00 (-8.5%) |  | -2.6c |  |
| level | ETH | 166 | 77 | -$6.34 (-0.4%) |  | -2.0c |  |
| level | SOL | 165 | 62 | -$427.11 (-25.3%) |  | -1.3c |  |
| level | **all** | 494 | 216 | -$574.45 (-11.4%) | -1.8 | -2.0c | -7.1 |
| lastmin | BTC | 27 | 6 | -$124.28 (-44.5%) |  |  |  |
| lastmin | ETH | 24 | 6 | -$35.18 (-14.1%) |  |  |  |
| lastmin | SOL | 25 | 9 | -$28.97 (-11.3%) |  |  |  |
| lastmin | **all** | 76 | 21 | -$188.43 (-24.0%) | -1.3 |  |  |

Prices gone half a second later (do not count): catchup 150, level 149, lastmin 52.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1053 checks. Our level 0.1267, catch-up 0.1246, Kalshi 0.1243.
- ETH: 1035 checks. Our level 0.1270, catch-up 0.1277, Kalshi 0.1272.
- SOL: 1033 checks. Our level 0.1238, catch-up 0.1215, Kalshi 0.1218.

Index check: our copy of the target differed from Kalshi's by 0.0824 hundredths of a percent on average over 528 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
