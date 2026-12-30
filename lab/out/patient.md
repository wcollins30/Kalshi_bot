# Waiting instead of paying the asking price: "no rain" bets

Run 2026-12-30 14:32 UTC. 627 markets, 2026-07-15 to 2026-12-28. Fake money, $10 a bet, after fees. Fee rate on waiting offers: 0.0.

**Verdict: NOT PASSED, drop it.**

| | Bets | Won | Average price | Profit | t by day |
|---|---|---|---|---|---|
| Taking (what the bot does now) | 627 | 596 | 92c | +$182.81 (+3.0%) | +3.0 |
| **Waiting, strict fills** | 334 | 304 | 88c | +$114.47 (+3.6%) | +1.9 |
| Waiting, middle fills | 377 | 348 | 90c | +$112.41 (+3.1%) | +2.0 |
| Waiting, easy fills | 497 | 466 | 90c | +$204.01 (+4.3%) | +3.3 |

## The catch: did the losers fill more often?

| Fills | Winners that filled | Losers that filled |
|---|---|---|
| strict | 51% of 596 | 97% of 31 |
| middle | 58% of 596 | 94% of 31 |
| easy | 78% of 596 | 100% of 31 |

## Taking, on the same markets

| | Bets | Won | Average price | Profit | t by day |
|---|---|---|---|---|---|
| taking, where waiting filled (strict) | 334 | 304 | 89c | +$51.51 (+1.6%) | +0.9 |
| taking, where waiting did not fill | 293 | 292 | 95c | +$131.30 (+4.6%) | +8.5 |

## By month, strict fills

| | Bets | Won | Average price | Profit | t by day |
|---|---|---|---|---|---|
| 2026-07 waiting | 25 | 23 | 89c | +$8.19 (+3.4%) | +0.7 |
| 2026-07 taking | 49 | 47 | 92c | +$17.95 (+3.8%) | +1.3 |
| 2026-08 waiting | 83 | 80 | 90c | +$57.81 (+7.3%) | +2.9 |
| 2026-08 taking | 140 | 137 | 93c | +$62.47 (+4.6%) | +3.2 |
| 2026-09 waiting | 52 | 48 | 90c | +$15.11 (+3.0%) | +0.8 |
| 2026-09 taking | 123 | 119 | 94c | +$35.26 (+3.0%) | +1.8 |
| 2026-10 waiting | 54 | 49 | 88c | +$15.14 (+2.9%) | +0.6 |
| 2026-10 taking | 90 | 85 | 92c | +$20.39 (+2.3%) | +0.9 |
| 2026-11 waiting | 55 | 50 | 87c | +$29.12 (+5.5%) | +1.0 |
| 2026-11 taking | 114 | 108 | 91c | +$38.61 (+3.5%) | +1.3 |
| 2026-12 waiting | 65 | 54 | 85c | -$10.90 (-1.8%) | -0.3 |
| 2026-12 taking | 111 | 100 | 89c | +$8.13 (+0.8%) | +0.2 |

0 markets had no trades at all in those 12 hours.
