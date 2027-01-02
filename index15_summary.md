# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-02T06:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 289 | 131 | -$381.84 (-13.0%) |  | -1.2c |  |
| catchup | ETH | 288 | 143 | -$66.23 (-2.3%) |  | -1.1c |  |
| catchup | SOL | 288 | 131 | -$306.10 (-10.5%) |  | -1.6c |  |
| catchup | **all** | 865 | 405 | -$754.17 (-8.6%) | -2.3 | -1.3c | -6.4 |
| level | BTC | 272 | 125 | -$242.63 (-8.8%) |  | -2.1c |  |
| level | ETH | 271 | 123 | -$20.86 (-0.8%) |  | -1.9c |  |
| level | SOL | 272 | 104 | -$464.14 (-16.7%) |  | -1.4c |  |
| level | **all** | 815 | 352 | -$727.63 (-8.8%) | -1.6 | -1.8c | -7.7 |
| lastmin | BTC | 45 | 10 | -$231.64 (-49.6%) |  |  |  |
| lastmin | ETH | 38 | 12 | -$10.76 (-2.7%) |  |  |  |
| lastmin | SOL | 37 | 12 | -$33.21 (-8.7%) |  |  |  |
| lastmin | **all** | 120 | 34 | -$275.61 (-22.2%) | -1.5 |  |  |

Prices gone half a second later (do not count): catchup 245, level 234, lastmin 83.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1717 checks. Our level 0.1326, catch-up 0.1317, Kalshi 0.1313.
- ETH: 1686 checks. Our level 0.1264, catch-up 0.1269, Kalshi 0.1268.
- SOL: 1686 checks. Our level 0.1317, catch-up 0.1309, Kalshi 0.1312.

Index check: our copy of the target differed from Kalshi's by 0.0800 hundredths of a percent on average over 864 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
