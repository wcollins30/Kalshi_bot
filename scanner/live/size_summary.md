# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-24T13:47+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 713 (42 open, 671 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 14 | $99 | +0.4c / 98% | 98% | +0.4c / 95% | 96% | +0.4c / 90% | 94% |
| KXBBSINGLE | 5 | $16 | +0.8c / 98% | 97% | +1.2c / 98% | 87% | +1.4c / 89% | 47% |
| KXDIESELD | 91 | $952 | +0.6c / 98% | 98% | +0.6c / 99% | 98% | +0.7c / 99% | 98% |
| KXRAIN | 305 | $91 | +0.9c / 98% | 97% | +1.0c / 99% | 95% | +1.2c / 99% | 87% |
| KXRAIN (storm filter) | 123 | $141 | +0.7c / 98% | 96% | +0.7c / 99% | 94% | +0.9c / 99% | 90% |
| KXRT | 9 | $738 | +0.6c / 98% | 99% | +0.6c / 99% | 99% | +0.7c / 99% | 99% |
| KXTRUMPACTD | 3 | $74 | +2.2c / 98% | 99% | +3.9c / 99% | 99% | +6.1c / 95% | 88% |
| KXTRUMPAPPROVE | 127 | $50 | +0.6c / 98% | 97% | +0.8c / 98% | 95% | +1.3c / 97% | 88% |
| KXTSAD | 28 | $37 | +1.1c / 98% | 97% | +1.5c / 98% | 90% | +2.1c / 96% | 79% |
| KXTSAW | 5 | $143 | +0.7c / 98% | 98% | +0.7c / 99% | 99% | +0.8c / 100% | 100% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 287 | $+65.29 (+2.3%) | $+173.08 (+2.5%) | $+169.91 (+2.4%) | $+337.43 (+2.4%) | $+329.98 (+2.4%) | $+561.98 (+2.0%) | $+483.09 (+1.9%) |
| KXTSAD | 27 | $-2.92 (-1.1%) | $-8.00 (-1.2%) | $+1.39 (+0.2%) | $-25.50 (-1.9%) | $-1.77 (-0.1%) | $-78.73 (-3.0%) | $+3.99 (+0.2%) |
| KXTRUMPAPPROVE | 120 | $-12.29 (-1.1%) | $-33.51 (-1.1%) | $-29.51 (-1.0%) | $-85.35 (-1.4%) | $-26.40 (-0.5%) | $-222.99 (-1.9%) | $-5.83 (-0.1%) |
| KXDIESELD | 81 | $+2.74 (+0.4%) | $+11.17 (+0.6%) | $+11.47 (+0.6%) | $+22.79 (+0.6%) | $+14.38 (+0.4%) | $+42.76 (+0.5%) | $+16.51 (+0.2%) |
| KXTSAW | 5 | $-6.70 (-13.8%) | $-15.68 (-12.8%) | $-15.68 (-12.8%) | $-31.91 (-12.9%) | $-31.92 (-12.9%) | $-63.96 (-12.8%) | $-63.51 (-12.8%) |
| KXRAIN (storm filter) | 117 | $+29.58 (+2.6%) | $+77.09 (+2.7%) | $+73.57 (+2.6%) | $+153.73 (+2.7%) | $+171.26 (+3.1%) | $+287.85 (+2.5%) | $+362.30 (+3.4%) |
| KXRT | 9 | $-4.97 (-5.7%) | $-11.37 (-5.1%) | $-11.71 (-5.3%) | $-23.46 (-5.3%) | $-22.83 (-5.1%) | $-47.79 (-5.3%) | $-44.98 (-5.0%) |
| KXBBSINGLE | 5 | $+3.03 (+6.2%) | $+6.91 (+5.7%) | $+7.75 (+6.4%) | $+12.83 (+5.2%) | $+14.89 (+6.8%) | $+24.02 (+5.4%) | $+15.31 (+6.5%) |
| KXTRUMPACTD | 3 | $-5.41 (-18.4%) | $-13.62 (-18.5%) | $-14.09 (-19.0%) | $-27.37 (-18.4%) | $-28.08 (-18.8%) | $-65.99 (-23.2%) | $-21.46 (-8.1%) |
| KXALBUMEQUIV | 14 | $+5.13 (+3.8%) | $+13.11 (+3.8%) | $+13.34 (+3.9%) | $+25.66 (+3.8%) | $+26.65 (+4.0%) | $+49.03 (+3.9%) | $+52.57 (+4.0%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 671 | $+54.40 (+0.8%) | $+151.50 (+0.9%) | $+158.76 (+1.0%) | $+261.58 (+0.8%) | $+348.89 (+1.1%) | $+289.22 (+0.4%) | $+601.53 (+1.0%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 668 | 601 | $+73.48 | +1.1% |
| 12h before close | 358 | 322 | $+8.22 | +0.2% |
| 6h before close | 242 | 217 | $-62.94 | -2.7% |
| 2h before close | 131 | 117 | $-43.89 | -3.5% |

Only bets logged after Dec 5 with all three checkpoints (668 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 641 | 577 | $+98.31 | +1.6% |
| Price 80-95c only | 273 | 251 | $+73.09 | +2.8% |
| Rain: 'no rain' only | 504 | 455 | $+67.07 | +1.4% |
| One bet per event on clustered markets | 525 | 470 | $+107.82 | +2.1% |
| All three filters | 166 | 150 | $+23.42 | +1.5% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
