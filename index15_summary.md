# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T03:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 184 | 83 | -$295.19 (-15.8%) |  | -1.5c |  |
| catchup | ETH | 184 | 94 | $29.62 (+1.6%) |  | -0.8c |  |
| catchup | SOL | 183 | 85 | -$186.49 (-10.1%) |  | -1.7c |  |
| catchup | **all** | 551 | 262 | -$452.06 (-8.1%) | -1.7 | -1.3c | -5.3 |
| level | BTC | 169 | 80 | -$128.06 (-7.5%) |  | -2.4c |  |
| level | ETH | 172 | 79 | -$5.08 (-0.3%) |  | -2.1c |  |
| level | SOL | 171 | 64 | -$445.80 (-25.5%) |  | -1.3c |  |
| level | **all** | 512 | 223 | -$578.94 (-11.1%) | -1.8 | -1.9c | -6.9 |
| lastmin | BTC | 29 | 7 | -$127.85 (-42.6%) |  |  |  |
| lastmin | ETH | 25 | 6 | -$45.58 (-17.6%) |  |  |  |
| lastmin | SOL | 25 | 9 | -$28.97 (-11.3%) |  |  |  |
| lastmin | **all** | 79 | 22 | -$202.40 (-24.8%) | -1.4 |  |  |

Prices gone half a second later (do not count): catchup 154, level 157, lastmin 55.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1089 checks. Our level 0.1290, catch-up 0.1270, Kalshi 0.1268.
- ETH: 1070 checks. Our level 0.1311, catch-up 0.1319, Kalshi 0.1314.
- SOL: 1068 checks. Our level 0.1235, catch-up 0.1212, Kalshi 0.1215.

Index check: our copy of the target differed from Kalshi's by 0.0816 hundredths of a percent on average over 546 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
