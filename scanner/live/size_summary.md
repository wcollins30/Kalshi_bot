# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-08T12:47+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 114 (54 open, 60 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 8 | $970 | +0.7c / 98% | 98% | +0.7c / 99% | 97% | +0.8c / 100% | 92% |
| KXRAIN | 47 | $73 | +0.8c / 98% | 97% | +0.9c / 98% | 95% | +1.1c / 96% | 86% |
| KXRAIN (storm filter) | 22 | $94 | +0.7c / 98% | 96% | +0.8c / 99% | 94% | +1.0c / 99% | 91% |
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
| KXDIESELD | 8 | $+9.80 (+12.7%) | $+25.08 (+12.8%) | $+25.07 (+12.8%) | $+50.49 (+12.7%) | $+49.43 (+12.7%) | $+100.26 (+12.6%) | $+92.23 (+12.5%) |
| KXTSAW | 2 | $-9.97 (-49.9%) | $-24.18 (-49.2%) | $-24.18 (-49.2%) | $-49.06 (-49.5%) | $-49.06 (-49.5%) | $-98.09 (-49.3%) | $-98.11 (-49.3%) |
| KXRAIN (storm filter) | 6 | $-4.79 (-8.3%) | $-12.99 (-8.8%) | $-12.49 (-8.5%) | $-24.95 (-8.4%) | $-25.49 (-8.6%) | $-51.35 (-8.6%) | $-49.31 (-8.3%) |
| KXRT | 2 | $+1.50 (+7.7%) | $+3.84 (+7.8%) | $+3.84 (+7.8%) | $+7.72 (+7.8%) | $+7.72 (+7.8%) | $+15.46 (+7.8%) | $+15.46 (+7.8%) |
| **All** | 60 | $-4.99 (-0.9%) | $-11.03 (-0.7%) | $-9.07 (-0.6%) | $-29.20 (-1.0%) | $-7.52 (-0.3%) | $-83.01 (-1.4%) | $-2.34 (-0.0%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 60 | 54 | $-4.99 | -0.9% |
| 12h before close | 37 | 32 | $-19.54 | -5.4% |
| 6h before close | 27 | 22 | $-31.37 | -11.9% |
| 2h before close | 11 | 8 | $-24.94 | -23.5% |

Only bets logged after Dec 5 with all three checkpoints (60 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 141 | 132 | $+73.29 | +5.3% |
| Price 80-95c only | 60 | 58 | $+45.74 | +8.0% |
| Rain: 'no rain' only | 103 | 97 | $+61.65 | +6.2% |
| One bet per event on clustered markets | 113 | 105 | $+67.47 | +6.1% |
| All three filters | 31 | 29 | $+14.09 | +4.7% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
