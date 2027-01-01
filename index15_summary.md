# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T07:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 200 | 89 | -$354.69 (-17.5%) |  | -1.4c |  |
| catchup | ETH | 200 | 102 | $9.34 (+0.5%) |  | -0.9c |  |
| catchup | SOL | 199 | 91 | -$209.97 (-10.4%) |  | -1.8c |  |
| catchup | **all** | 599 | 282 | -$555.32 (-9.2%) | -2.0 | -1.4c | -5.5 |
| level | BTC | 185 | 89 | -$119.85 (-6.4%) |  | -2.3c |  |
| level | ETH | 188 | 88 | -$9.22 (-0.5%) |  | -1.9c |  |
| level | SOL | 187 | 67 | -$547.47 (-28.7%) |  | -1.4c |  |
| level | **all** | 560 | 244 | -$676.54 (-11.9%) | -2.0 | -1.9c | -7.1 |
| lastmin | BTC | 34 | 8 | -$168.07 (-47.9%) |  |  |  |
| lastmin | ETH | 28 | 7 | -$65.77 (-22.6%) |  |  |  |
| lastmin | SOL | 27 | 10 | -$37.10 (-13.4%) |  |  |  |
| lastmin | **all** | 89 | 25 | -$270.94 (-29.5%) | -1.9 |  |  |

Prices gone half a second later (do not count): catchup 164, level 170, lastmin 61.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1185 checks. Our level 0.1286, catch-up 0.1267, Kalshi 0.1265.
- ETH: 1162 checks. Our level 0.1295, catch-up 0.1303, Kalshi 0.1298.
- SOL: 1163 checks. Our level 0.1264, catch-up 0.1242, Kalshi 0.1244.

Index check: our copy of the target differed from Kalshi's by 0.0783 hundredths of a percent on average over 594 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
