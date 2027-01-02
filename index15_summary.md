# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T10:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 307 | 142 | -$354.04 (-11.4%) |  | -1.2c |  |
| catchup | ETH | 306 | 149 | -$111.33 (-3.6%) |  | -1.2c |  |
| catchup | SOL | 306 | 142 | -$233.87 (-7.5%) |  | -1.6c |  |
| catchup | **all** | 919 | 433 | -$699.24 (-7.5%) | -2.0 | -1.3c | -6.7 |
| level | BTC | 289 | 137 | -$225.63 (-7.7%) |  | -2.2c |  |
| level | ETH | 287 | 130 | -$68.57 (-2.3%) |  | -2.0c |  |
| level | SOL | 290 | 112 | -$471.93 (-15.9%) |  | -1.4c |  |
| level | **all** | 866 | 379 | -$766.13 (-8.7%) | -1.7 | -1.9c | -8.3 |
| lastmin | BTC | 48 | 11 | -$235.76 (-47.4%) |  |  |  |
| lastmin | ETH | 41 | 13 | $66.98 (+15.8%) |  |  |  |
| lastmin | SOL | 39 | 12 | -$54.24 (-13.5%) |  |  |  |
| lastmin | **all** | 128 | 36 | -$223.02 (-16.8%) | -1.1 |  |  |

Prices gone half a second later (do not count): catchup 254, level 248, lastmin 87.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1824 checks. Our level 0.1318, catch-up 0.1309, Kalshi 0.1306.
- ETH: 1793 checks. Our level 0.1288, catch-up 0.1289, Kalshi 0.1290.
- SOL: 1792 checks. Our level 0.1316, catch-up 0.1313, Kalshi 0.1314.

Index check: our copy of the target differed from Kalshi's by 0.0800 hundredths of a percent on average over 918 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
