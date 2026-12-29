# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-29T14:47+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 882 (32 open, 850 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 14 | $99 | +0.4c / 98% | 98% | +0.4c / 95% | 96% | +0.4c / 90% | 94% |
| KXBBSINGLE | 5 | $16 | +0.8c / 98% | 97% | +1.2c / 98% | 87% | +1.4c / 89% | 47% |
| KXDIESELD | 133 | $952 | +0.7c / 98% | 98% | +0.6c / 99% | 98% | +0.7c / 99% | 98% |
| KXRAIN | 363 | $86 | +0.9c / 98% | 97% | +1.0c / 99% | 95% | +1.3c / 99% | 87% |
| KXRAIN (storm filter) | 150 | $168 | +0.7c / 98% | 96% | +0.7c / 99% | 94% | +0.9c / 99% | 90% |
| KXRT | 16 | $403 | +0.8c / 98% | 98% | +0.9c / 99% | 97% | +0.9c / 99% | 92% |
| KXTRUMPACTD | 5 | $74 | +1.6c / 98% | 99% | +2.6c / 99% | 99% | +4.0c / 97% | 85% |
| KXTRUMPAPPROVE | 152 | $47 | +0.6c / 98% | 97% | +0.8c / 98% | 95% | +1.3c / 95% | 88% |
| KXTSAD | 33 | $37 | +1.1c / 98% | 97% | +1.4c / 98% | 91% | +1.9c / 97% | 81% |
| KXTSAW | 8 | $143 | +0.6c / 98% | 98% | +0.6c / 99% | 99% | +0.9c / 99% | 93% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 349 | $+50.89 (+1.5%) | $+138.51 (+1.6%) | $+128.33 (+1.5%) | $+260.12 (+1.5%) | $+242.04 (+1.5%) | $+370.96 (+1.1%) | $+318.51 (+1.0%) |
| KXTSAD | 33 | $+3.70 (+1.2%) | $+8.70 (+1.1%) | $+18.16 (+2.3%) | $+7.81 (+0.5%) | $+32.05 (+2.1%) | $-15.39 (-0.5%) | $+69.54 (+2.6%) |
| KXTRUMPAPPROVE | 143 | $-7.21 (-0.5%) | $-22.35 (-0.6%) | $-17.68 (-0.5%) | $-64.75 (-0.9%) | $-0.84 (-0.0%) | $-200.21 (-1.5%) | $+42.02 (+0.3%) |
| KXDIESELD | 128 | $-87.38 (-7.1%) | $-217.51 (-6.9%) | $-217.21 (-6.9%) | $-437.11 (-6.9%) | $-445.62 (-7.1%) | $-881.24 (-6.9%) | $-859.72 (-6.8%) |
| KXTSAW | 8 | $-5.12 (-6.6%) | $-11.77 (-6.0%) | $-11.77 (-6.0%) | $-23.93 (-6.1%) | $-23.95 (-6.1%) | $-50.94 (-6.4%) | $-52.56 (-7.0%) |
| KXRAIN (storm filter) | 147 | $+20.70 (+1.5%) | $+57.37 (+1.6%) | $+51.95 (+1.5%) | $+113.23 (+1.6%) | $+125.12 (+1.8%) | $+198.81 (+1.4%) | $+251.25 (+1.9%) |
| KXRT | 16 | $-5.80 (-3.7%) | $-13.71 (-3.5%) | $-13.20 (-3.4%) | $-27.51 (-3.5%) | $-17.94 (-2.3%) | $-55.33 (-3.5%) | $+1.00 (+0.1%) |
| KXBBSINGLE | 5 | $+3.03 (+6.2%) | $+6.91 (+5.7%) | $+7.75 (+6.4%) | $+12.83 (+5.2%) | $+14.89 (+6.8%) | $+24.02 (+5.4%) | $+15.31 (+6.5%) |
| KXTRUMPACTD | 4 | $-5.14 (-13.1%) | $-13.02 (-13.3%) | $-13.40 (-13.6%) | $-26.28 (-13.3%) | $-26.68 (-13.4%) | $-63.95 (-16.7%) | $-19.81 (-6.1%) |
| KXALBUMEQUIV | 14 | $+5.13 (+3.8%) | $+13.11 (+3.8%) | $+13.34 (+3.9%) | $+25.66 (+3.8%) | $+26.65 (+4.0%) | $+49.03 (+3.9%) | $+52.57 (+4.0%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 850 | $-46.28 (-0.6%) | $-101.44 (-0.5%) | $-101.41 (-0.5%) | $-257.20 (-0.6%) | $-171.55 (-0.4%) | $-821.20 (-1.0%) | $-378.35 (-0.5%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 847 | 751 | $-27.20 | -0.3% |
| 12h before close | 438 | 391 | $-5.19 | -0.1% |
| 6h before close | 299 | 269 | $-80.80 | -2.8% |
| 2h before close | 151 | 135 | $-55.90 | -3.8% |

Only bets logged after Dec 5 with all three checkpoints (847 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 790 | 701 | $+6.51 | +0.1% |
| Price 80-95c only | 337 | 306 | $+58.51 | +1.8% |
| Rain: 'no rain' only | 632 | 561 | $-31.74 | -0.5% |
| One bet per event on clustered markets | 656 | 577 | $+12.03 | +0.2% |
| All three filters | 217 | 193 | $+2.15 | +0.1% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
