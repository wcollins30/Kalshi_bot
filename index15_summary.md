# Version 2 coin bot (official index + live books): PAPER results

Written 2027-01-01T08:08 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 202 | 90 | -$354.90 (-17.3%) |  | -1.4c |  |
| catchup | ETH | 202 | 102 | -$11.09 (-0.5%) |  | -0.9c |  |
| catchup | SOL | 201 | 91 | -$230.54 (-11.3%) |  | -1.8c |  |
| catchup | **all** | 605 | 283 | -$596.53 (-9.7%) | -2.2 | -1.4c | -5.6 |
| level | BTC | 187 | 90 | -$124.76 (-6.6%) |  | -2.3c |  |
| level | ETH | 190 | 88 | -$29.65 (-1.5%) |  | -1.9c |  |
| level | SOL | 189 | 69 | -$534.40 (-27.7%) |  | -1.4c |  |
| level | **all** | 566 | 247 | -$688.81 (-12.0%) | -2.1 | -1.9c | -7.1 |
| lastmin | BTC | 34 | 8 | -$168.07 (-47.9%) |  |  |  |
| lastmin | ETH | 28 | 7 | -$65.77 (-22.6%) |  |  |  |
| lastmin | SOL | 28 | 11 | -$14.49 (-5.0%) |  |  |  |
| lastmin | **all** | 90 | 26 | -$248.33 (-26.7%) | -1.7 |  |  |

Prices gone half a second later (do not count): catchup 165, level 172, lastmin 62.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 1197 checks. Our level 0.1277, catch-up 0.1259, Kalshi 0.1257.
- ETH: 1174 checks. Our level 0.1291, catch-up 0.1299, Kalshi 0.1294.
- SOL: 1175 checks. Our level 0.1267, catch-up 0.1246, Kalshi 0.1246.

Index check: our copy of the target differed from Kalshi's by 0.0778 hundredths of a percent on average over 600 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
