# Do Kalshi markets overreact to news shocks? (backtest)

1233 shocks (25+ point move in 24h, 24h+ before close, not yet decided) in 165 news series. Bet placed one hour after the shock at the real ask, $10, held to settlement, after fees.

| Strategy | Result |
|---|---|
| FADE the move | 1233 bets, won 30%, avg price 33c, return -12.5%, chance it's a loser 97% |
| FOLLOW the move | 1214 bets, won 70%, avg price 70c, return -2.0%, chance it's a loser 81% |

Price 24h later came back toward where it started by +0.3 points on average (42% of shocks moved back); 72h later +2.7 points.

## Fade, by size of the move

| Move | Result |
|---|---|
| (0.25, 0.35] | 753 bets, won 34%, avg price 36c, return -4.5%, chance it's a loser 72% |
| (0.35, 0.5] | 231 bets, won 28%, avg price 34c, return -25.4%, chance it's a loser 99% |
| (0.5, 1.0] | 149 bets, won 8%, avg price 15c, return -69.0%, chance it's a loser 100% |

## Fade, by the price we'd pay (cheap = longshot, like Jensen at 2c)

| Price | Result |
|---|---|
| (0.0, 0.1] | 224 bets, won 5%, avg price 6c, return -1.2%, chance it's a loser 56% |
| (0.1, 0.25] | 313 bets, won 15%, avg price 18c, return -21.2%, chance it's a loser 97% |
| (0.25, 0.5] | 387 bets, won 36%, avg price 38c, return -8.5%, chance it's a loser 90% |
| (0.5, 0.75] | 271 bets, won 52%, avg price 61c, return -18.1%, chance it's a loser 100% |
| (0.75, 1.0] | 38 bets, won 76%, avg price 82c, return -9.0%, chance it's a loser 86% |

## Fade vs follow, by category

| Category | Fade | Follow |
|---|---|---|
| Economics | 285 bets, won 36%, avg price 40c, return -11.9%, chance it's a loser 85% | 284 bets, won 64%, avg price 64c, return -3.6%, chance it's a loser 76% |
| Elections | 229 bets, won 16%, avg price 21c, return -33.6%, chance it's a loser 93% | 218 bets, won 83%, avg price 82c, return +2.9%, chance it's a loser 29% |
| Politics | 404 bets, won 35%, avg price 36c, return -3.5%, chance it's a loser 65% | 397 bets, won 64%, avg price 67c, return -5.7%, chance it's a loser 92% |
| Science and Technology | 315 bets, won 28%, avg price 33c, return -9.0%, chance it's a loser 73% | 315 bets, won 72%, avg price 70c, return +0.6%, chance it's a loser 44% |

## Fade, by time left when the shock hit

| Time to close | Result |
|---|---|
| 1-3 days | 263 bets, won 21%, avg price 29c, return -47.6%, chance it's a loser 100% |
| 3-7 days | 454 bets, won 34%, avg price 34c, return +11.1%, chance it's a loser 20% |
| 1-4 weeks | 516 bets, won 31%, avg price 35c, return -15.2%, chance it's a loser 91% |

Read with care: one bet per market (its first shock); markets sampled by volume (top 50 per series), last ~18 months.
