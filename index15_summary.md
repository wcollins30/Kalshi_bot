# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-30T03:43 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 3 | 3 | $35.79 (+118.5%) |  | -0.0c |  |
| catchup | ETH | 3 | 2 | $9.26 (+30.1%) |  | +1.4c |  |
| catchup | SOL | 3 | 2 | $1.85 (+6.1%) |  | +3.5c |  |
| catchup | **all** | 9 | 7 | $46.90 (+51.5%) | +0.0 | +1.6c | +0.0 |
| level | BTC | 3 | 3 | $29.68 (+97.9%) |  | +2.5c |  |
| level | ETH | 2 | 0 | -$20.73 (-100.0%) |  | -7.9c |  |
| level | SOL | 2 | 0 | -$20.93 (-100.0%) |  | -7.0c |  |
| level | **all** | 7 | 3 | -$11.98 (-16.6%) | +0.0 | +0.1c | +0.0 |
| lastmin | BTC | 0 | 0 | $0.00 |  |  |  |
| lastmin | ETH | 0 | 0 | $0.00 |  |  |  |
| lastmin | SOL | 0 | 0 | $0.00 |  |  |  |
| lastmin | **all** | 0 | 0 | $0.00 |  |  |  |

Prices gone half a second later (do not count): catchup 5, level 1, lastmin 0.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 15 checks. Our level 0.1076, catch-up 0.1123, Kalshi 0.1101.
- ETH: 15 checks. Our level 0.0836, catch-up 0.0837, Kalshi 0.0806.
- SOL: 14 checks. Our level 0.0718, catch-up 0.0752, Kalshi 0.0653.

Index check: our copy of the target differed from Kalshi's by 0.0331 hundredths of a percent on average over 12 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
