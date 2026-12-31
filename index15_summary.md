# Version 2 coin bot (official index + live books): PAPER results

Written 2026-12-31T15:38 UTC. Connected. Fake money, live prices, $10 a bet, fees included.

| Rule | Coin | Settled | Won | Profit | t | Gain 15s later, after fees | t |
|---|---|---|---|---|---|---|---|
| catchup | BTC | 137 | 70 | -$73.96 (-5.3%) |  | -1.8c |  |
| catchup | ETH | 136 | 70 | $31.65 (+2.3%) |  | -0.7c |  |
| catchup | SOL | 135 | 59 | -$225.71 (-16.5%) |  | -2.0c |  |
| catchup | **all** | 408 | 199 | -$268.02 (-6.5%) | -1.1 | -1.5c | -5.0 |
| level | BTC | 122 | 58 | -$136.61 (-11.0%) |  | -2.7c |  |
| level | ETH | 127 | 56 | -$44.35 (-3.4%) |  | -1.8c |  |
| level | SOL | 123 | 46 | -$348.59 (-27.7%) |  | -1.4c |  |
| level | **all** | 372 | 160 | -$529.55 (-14.0%) | -2.0 | -2.0c | -6.0 |
| lastmin | BTC | 14 | 2 | -$110.39 (-75.4%) |  |  |  |
| lastmin | ETH | 12 | 1 | -$85.66 (-68.2%) |  |  |  |
| lastmin | SOL | 17 | 5 | -$27.70 (-15.8%) |  |  |  |
| lastmin | **all** | 43 | 8 | -$223.75 (-50.0%) | -2.4 |  |  |

Prices gone half a second later (do not count): catchup 122, level 110, lastmin 34.

## Odds compared with Kalshi's price (average miss, lower is better)

- BTC: 807 checks. Our level 0.1208, catch-up 0.1187, Kalshi 0.1185.
- ETH: 794 checks. Our level 0.1288, catch-up 0.1288, Kalshi 0.1285.
- SOL: 788 checks. Our level 0.1203, catch-up 0.1176, Kalshi 0.1183.

Index check: our copy of the target differed from Kalshi's by 0.0807 hundredths of a percent on average over 402 windows since the last restart.

Rule set before the first bet: judge each rule once, coins together, at 1,000 settled bets, counting each window once. catchup and level need a profit after fees AND a gain above zero with t >= 2.5; lastmin needs a profit with t >= 2.5. Otherwise drop it. No tuning before that.
