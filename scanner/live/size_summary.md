# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2027-01-01T15:03+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 968 (31 open, 937 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 14 | $99 | +0.4c / 98% | 98% | +0.4c / 95% | 96% | +0.4c / 90% | 94% |
| KXARTISTSTREAMSY | 1 | $14 | +0.6c / 99% | 55% | +0.8c / 99% | 27% | +1.0c / 100% | 14% |
| KXBBSINGLE | 5 | $16 | +0.8c / 98% | 97% | +1.2c / 98% | 87% | +1.4c / 89% | 47% |
| KXDIESELD | 147 | $950 | +0.7c / 98% | 98% | +0.7c / 99% | 99% | +0.7c / 99% | 98% |
| KXRAIN | 397 | $86 | +0.9c / 98% | 97% | +1.0c / 99% | 95% | +1.3c / 99% | 87% |
| KXRAIN (storm filter) | 162 | $187 | +0.7c / 98% | 96% | +0.7c / 99% | 94% | +0.9c / 99% | 90% |
| KXRT | 16 | $403 | +0.8c / 98% | 98% | +0.9c / 99% | 97% | +0.9c / 99% | 92% |
| KXTRUMPACTD | 6 | $74 | +1.5c / 98% | 99% | +2.3c / 99% | 99% | +3.5c / 95% | 87% |
| KXTRUMPAPPROVE | 173 | $47 | +0.6c / 98% | 98% | +0.9c / 98% | 95% | +1.3c / 95% | 86% |
| KXTSAD | 36 | $68 | +1.0c / 98% | 97% | +1.4c / 98% | 92% | +2.0c / 97% | 82% |
| KXTSAW | 8 | $143 | +0.6c / 98% | 98% | +0.6c / 99% | 99% | +0.9c / 99% | 93% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 380 | $+47.63 (+1.3%) | $+128.65 (+1.4%) | $+118.32 (+1.3%) | $+237.80 (+1.3%) | $+231.67 (+1.3%) | $+318.05 (+0.8%) | $+333.93 (+1.0%) |
| KXTSAD | 36 | $-4.74 (-1.4%) | $-12.43 (-1.4%) | $-2.97 (-0.3%) | $-35.11 (-2.0%) | $-10.88 (-0.7%) | $-104.42 (-3.0%) | $-20.51 (-0.7%) |
| KXTRUMPAPPROVE | 167 | $-6.54 (-0.4%) | $-23.55 (-0.6%) | $-12.06 (-0.3%) | $-72.15 (-0.9%) | $+6.75 (+0.1%) | $-236.21 (-1.5%) | $+54.86 (+0.4%) |
| KXDIESELD | 147 | $-73.90 (-5.2%) | $-184.29 (-5.1%) | $-183.99 (-5.1%) | $-370.20 (-5.1%) | $-378.71 (-5.2%) | $-746.92 (-5.1%) | $-725.40 (-5.0%) |
| KXTSAW | 8 | $-5.12 (-6.6%) | $-11.77 (-6.0%) | $-11.77 (-6.0%) | $-23.93 (-6.1%) | $-23.95 (-6.1%) | $-50.94 (-6.4%) | $-52.56 (-7.0%) |
| KXRAIN (storm filter) | 155 | $+31.92 (+2.1%) | $+84.89 (+2.2%) | $+77.24 (+2.1%) | $+167.99 (+2.2%) | $+169.57 (+2.3%) | $+307.37 (+2.0%) | $+321.02 (+2.3%) |
| KXRT | 16 | $-5.80 (-3.7%) | $-13.71 (-3.5%) | $-13.20 (-3.4%) | $-27.51 (-3.5%) | $-17.94 (-2.3%) | $-55.33 (-3.5%) | $+1.00 (+0.1%) |
| KXBBSINGLE | 5 | $+3.03 (+6.2%) | $+6.91 (+5.7%) | $+7.75 (+6.4%) | $+12.83 (+5.2%) | $+14.89 (+6.8%) | $+24.02 (+5.4%) | $+15.31 (+6.5%) |
| KXTRUMPACTD | 6 | $-2.75 (-4.8%) | $-6.64 (-4.5%) | $-7.02 (-4.7%) | $-13.51 (-4.5%) | $-13.93 (-4.7%) | $-41.07 (-7.2%) | $+5.95 (+1.1%) |
| KXALBUMEQUIV | 14 | $+5.13 (+3.8%) | $+13.11 (+3.8%) | $+13.34 (+3.9%) | $+25.66 (+3.8%) | $+26.65 (+4.0%) | $+49.03 (+3.9%) | $+52.57 (+4.0%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 937 | $-30.22 (-0.3%) | $-66.51 (-0.3%) | $-62.04 (-0.3%) | $-195.40 (-0.4%) | $-93.15 (-0.2%) | $-733.38 (-0.8%) | $-210.29 (-0.3%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 934 | 830 | $-11.14 | -0.1% |
| 12h before close | 489 | 437 | $-4.91 | -0.1% |
| 6h before close | 328 | 296 | $-74.77 | -2.4% |
| 2h before close | 166 | 149 | $-53.39 | -3.3% |

Only bets logged after Dec 5 with all three checkpoints (934 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 869 | 772 | $+11.35 | +0.1% |
| Price 80-95c only | 376 | 341 | $+60.68 | +1.7% |
| Rain: 'no rain' only | 695 | 619 | $-13.10 | -0.2% |
| One bet per event on clustered markets | 714 | 629 | $+17.30 | +0.2% |
| All three filters | 236 | 211 | $+15.55 | +0.7% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
