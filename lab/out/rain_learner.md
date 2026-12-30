# Rain learner for the "no rain" bets: the one-time test

Run 2026-12-30 14:43 UTC. 4,671 markets, 2026-07-15 to 2026-12-28. Fake money, $10 a bet, after fees.

**Verdict: NOT PASSED, drop it.**

| Bets | Number | Won | Average price | Profit | t by day |
|---|---|---|---|---|---|
| **learner's picks, 1c worse (the test)** | 312 | 280 | 87c | +$73.41 (+2.4%) | +1.1 |
| learner's picks, at the ask | 312 | 280 | 86c | +$103.25 (+3.4%) | +1.5 |
| every such "no rain", 1c worse | 1261 | 1166 | 91c | +$101.37 (+0.8%) | +0.9 |
| learner passed on these, 1c worse | 949 | 886 | 93c | +$27.96 (+0.3%) | +0.3 |

For information: the norain bot's own rule (1c gap), split by the learner, at the ask

| Bets | Number | Won | Average price | Profit | t by day |
|---|---|---|---|---|---|
| all | 624 | 593 | 92c | +$179.20 (+3.0%) | +2.9 |
| learner sees no loss (edge 0+) | 385 | 371 | 92c | +$152.83 (+4.1%) | +3.7 |
| learner says overpriced | 239 | 222 | 91c | +$26.37 (+1.1%) | +0.5 |

## Whose odds are better? (average miss, lower is better)

| Markets | Number | Learner | Kalshi | Raw forecast | Learner ahead by | t by day |
|---|---|---|---|---|---|---|
| all | 4671 | 0.0658 | 0.0630 | 0.0707 | -4.5% | -1.8 |
| "no rain" 70-98c, gap 5c or less | 1261 | 0.0692 | 0.0642 | 0.0768 | -7.7% | -2.3 |

| Learner's picks by month, 1c worse | Number | Won | Average price | Profit | t by day |
|---|---|---|---|---|---|
| 2026-07 | 41 | 37 | 89c | +$0.37 (+0.1%) | +0.0 |
| 2026-08 | 78 | 71 | 88c | +$21.54 (+2.9%) | +0.6 |
| 2026-09 | 74 | 69 | 87c | +$47.57 (+6.7%) | +2.0 |
| 2026-10 | 44 | 36 | 87c | -$35.45 (-8.3%) | -1.0 |
| 2026-11 | 43 | 37 | 86c | -$1.47 (-0.4%) | -0.1 |
| 2026-12 | 32 | 30 | 82c | +$40.85 (+13.2%) | +2.8 |

| Learner's chance of rain | Markets | Really rained | Kalshi's price |
|---|---|---|---|
| 0-5% | 2453 | 1% | 3c |
| 5-10% | 277 | 5% | 11c |
| 10-20% | 294 | 12% | 19c |
| 20-40% | 349 | 31% | 33c |
| 40-70% | 439 | 49% | 54c |
| 70-90% | 339 | 81% | 77c |
| 90-100% | 520 | 98% | 95c |

Learned from 91,053 station-days since 2020-03-01. 1 forecast downloads failed.
