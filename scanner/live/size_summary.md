# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-08T05:02+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 100 (44 open, 56 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 8 | $970 | +0.7c / 98% | 98% | +0.7c / 99% | 97% | +0.8c / 100% | 92% |
| KXRAIN | 40 | $101 | +0.7c / 98% | 98% | +0.8c / 99% | 97% | +1.0c / 98% | 87% |
| KXRAIN (storm filter) | 15 | $109 | +0.6c / 98% | 95% | +0.7c / 99% | 92% | +0.9c / 99% | 89% |
| KXRT | 2 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPACTD | 1 | $74 | +0.7c / 97% | 97% | +0.7c / 99% | 99% | +2.7c / 100% | 100% |
| KXTRUMPAPPROVE | 24 | $46 | +0.6c / 98% | 95% | +0.8c / 99% | 92% | +1.0c / 100% | 83% |
| KXTSAD | 7 | $19 | +0.9c / 97% | 94% | +1.2c / 99% | 90% | +1.5c / 100% | 82% |
| KXTSAW | 2 | $196 | +0.8c / 98% | 98% | +0.8c / 99% | 99% | +0.8c / 100% | 100% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 22 | $+8.09 (+3.8%) | $+20.48 (+3.8%) | $+21.97 (+4.1%) | $+36.11 (+3.3%) | $+44.89 (+4.2%) | $+54.12 (+2.5%) | $+34.67 (+1.8%) |
| KXTSAD | 4 | $-8.06 (-20.6%) | $-20.34 (-20.9%) | $-20.26 (-20.8%) | $-42.12 (-21.3%) | $-41.48 (-20.9%) | $-84.99 (-21.3%) | $-44.17 (-12.3%) |
| KXTRUMPAPPROVE | 16 | $-1.56 (-1.0%) | $-2.92 (-0.7%) | $-3.02 (-0.8%) | $-7.39 (-0.9%) | $+6.47 (+0.9%) | $-18.42 (-1.2%) | $+46.89 (+3.5%) |
| KXDIESELD | 4 | $+4.20 (+10.8%) | $+10.63 (+10.8%) | $+10.62 (+10.8%) | $+21.38 (+10.8%) | $+20.32 (+10.6%) | $+41.82 (+10.5%) | $+33.79 (+9.9%) |
| KXTSAW | 2 | $-9.97 (-49.9%) | $-24.18 (-49.2%) | $-24.18 (-49.2%) | $-49.06 (-49.5%) | $-49.06 (-49.5%) | $-98.09 (-49.3%) | $-98.11 (-49.3%) |
| KXRAIN (storm filter) | 6 | $-4.79 (-8.3%) | $-12.99 (-8.8%) | $-12.49 (-8.5%) | $-24.95 (-8.4%) | $-25.49 (-8.6%) | $-51.35 (-8.6%) | $-49.31 (-8.3%) |
| KXRT | 2 | $+1.50 (+7.7%) | $+3.84 (+7.8%) | $+3.84 (+7.8%) | $+7.72 (+7.8%) | $+7.72 (+7.8%) | $+15.46 (+7.8%) | $+15.46 (+7.8%) |
| **All** | 56 | $-10.59 (-1.9%) | $-25.48 (-1.9%) | $-23.52 (-1.7%) | $-58.31 (-2.1%) | $-36.63 (-1.4%) | $-141.45 (-2.6%) | $-60.78 (-1.2%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 56 | 50 | $-10.59 | -1.9% |
| 12h before close | 33 | 28 | $-25.14 | -7.8% |
| 6h before close | 24 | 19 | $-34.46 | -14.7% |
| 2h before close | 9 | 6 | $-26.05 | -29.9% |

Only bets logged after Dec 5 with all three checkpoints (56 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 137 | 128 | $+67.69 | +5.1% |
| Price 80-95c only | 58 | 56 | $+43.96 | +7.9% |
| Rain: 'no rain' only | 99 | 93 | $+56.05 | +5.8% |
| One bet per event on clustered markets | 109 | 101 | $+61.87 | +5.8% |
| All three filters | 29 | 27 | $+12.31 | +4.4% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
