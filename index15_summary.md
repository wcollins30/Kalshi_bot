# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T08:03 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 20 | 9 | -$43.41 (-21.4%) |  | -0.4c |  |
| catchup | ETH | 21 | 10 | -$9.48 (-4.4%) |  | -0.5c |  |
| catchup | SOL | 21 | 9 | -$50.37 (-23.6%) |  | -1.6c |  |
| catchup | **all** | 62 | 28 | -$103.26 (-16.4%) | -1.1 | -0.8c | -1.5 |
| level | BTC | 18 | 8 | -$21.64 (-11.7%) |  | -1.5c |  |
| level | ETH | 17 | 6 | -$48.73 (-28.0%) |  | -0.7c |  |
| level | SOL | 18 | 6 | -$68.17 (-37.0%) |  | -3.9c |  |
| level | **all** | 53 | 20 | -$138.54 (-25.5%) | -1.5 | -1.5c | -1.8 |
| lastmin | BTC | 1 | 0 | -$10.59 (-100.0%) |  |  |  |
| lastmin | ETH | 2 | 1 | $19.30 (+93.2%) |  |  |  |
| lastmin | SOL | 3 | 0 | -$31.61 (-100.0%) |  |  |  |
| lastmin | **all** | 6 | 1 | -$22.90 (-36.4%) | +0.0 |  |  |

Prices gone half a second later (do not count): catchup 18, level 9, lastmin 3.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 115 checks. Our level 0.0735, catch-up 0.0703, Kalshi 0.0697.
- ETH: 113 checks. Our level 0.0898, catch-up 0.0892, Kalshi 0.0901.
- SOL: 111 checks. Our level 0.0855, catch-up 0.0811, Kalshi 0.0803.

Index check: our copy of the target differed from Kalshi's by 0.0693 hundredths of a percent on average over 48 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
