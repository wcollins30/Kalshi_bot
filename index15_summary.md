# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T07:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 198 | 87 | -$372.93 (-18.6%) |  | -1.4c |  |
| catchup | ETH | 198 | 101 | $13.40 (+0.7%) |  | -0.8c |  |
| catchup | SOL | 197 | 91 | -$189.56 (-9.5%) |  | -1.8c |  |
| catchup | **all** | 593 | 279 | -$549.09 (-9.1%) | -2.0 | -1.3c | -5.4 |
| level | BTC | 183 | 87 | -$128.10 (-6.9%) |  | -2.3c |  |
| level | ETH | 186 | 87 | -$9.01 (-0.5%) |  | -1.9c |  |
| level | SOL | 185 | 67 | -$526.96 (-27.9%) |  | -1.3c |  |
| level | **all** | 554 | 241 | -$664.07 (-11.8%) | -2.0 | -1.9c | -7.0 |
| lastmin | BTC | 34 | 8 | -$168.07 (-47.9%) |  |  |  |
| lastmin | ETH | 28 | 7 | -$65.77 (-22.6%) |  |  |  |
| lastmin | SOL | 27 | 10 | -$37.10 (-13.4%) |  |  |  |
| lastmin | **all** | 89 | 25 | -$270.94 (-29.5%) | -1.9 |  |  |

Prices gone half a second later (do not count): catchup 161, level 167, lastmin 61.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1173 checks. Our level 0.1291, catch-up 0.1272, Kalshi 0.1270.
- ETH: 1150 checks. Our level 0.1301, catch-up 0.1309, Kalshi 0.1304.
- SOL: 1151 checks. Our level 0.1268, catch-up 0.1246, Kalshi 0.1248.

Index check: our copy of the target differed from Kalshi's by 0.0788 hundredths of a percent on average over 588 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
