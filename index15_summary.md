# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T04:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 188 | 83 | -$335.91 (-17.6%) |  | -1.5c |  |
| catchup | ETH | 188 | 96 | $27.25 (+1.4%) |  | -0.8c |  |
| catchup | SOL | 187 | 88 | -$152.05 (-8.0%) |  | -1.7c |  |
| catchup | **all** | 563 | 267 | -$460.71 (-8.1%) | -1.7 | -1.3c | -5.3 |
| level | BTC | 173 | 81 | -$154.10 (-8.8%) |  | -2.4c |  |
| level | ETH | 176 | 82 | $6.90 (+0.4%) |  | -2.0c |  |
| level | SOL | 175 | 65 | -$460.06 (-25.7%) |  | -1.3c |  |
| level | **all** | 524 | 228 | -$607.26 (-11.4%) | -1.9 | -1.9c | -7.0 |
| lastmin | BTC | 31 | 8 | -$136.93 (-42.8%) |  |  |  |
| lastmin | ETH | 26 | 6 | -$56.21 (-20.8%) |  |  |  |
| lastmin | SOL | 25 | 9 | -$28.97 (-11.3%) |  |  |  |
| lastmin | **all** | 82 | 23 | -$222.11 (-26.2%) | -1.6 |  |  |

Prices gone half a second later (do not count): catchup 155, level 160, lastmin 58.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1113 checks. Our level 0.1294, catch-up 0.1273, Kalshi 0.1273.
- ETH: 1093 checks. Our level 0.1313, catch-up 0.1321, Kalshi 0.1318.
- SOL: 1091 checks. Our level 0.1254, catch-up 0.1232, Kalshi 0.1235.

Index check: our copy of the target differed from Kalshi's by 0.0805 hundredths of a percent on average over 558 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
