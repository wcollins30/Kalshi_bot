# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-29T01:17+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 860 (25 open, 835 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 14 | $99 | +0.4c / 98% | 98% | +0.4c / 95% | 96% | +0.4c / 90% | 94% |
| KXBBSINGLE | 5 | $16 | +0.8c / 98% | 97% | +1.2c / 98% | 87% | +1.4c / 89% | 47% |
| KXDIESELD | 128 | $960 | +0.6c / 98% | 98% | +0.6c / 99% | 98% | +0.7c / 99% | 98% |
| KXRAIN | 352 | $86 | +0.9c / 98% | 97% | +1.0c / 99% | 94% | +1.3c / 99% | 87% |
| KXRAIN (storm filter) | 147 | $157 | +0.7c / 98% | 96% | +0.7c / 99% | 94% | +0.9c / 99% | 90% |
| KXRT | 16 | $403 | +0.8c / 98% | 98% | +0.9c / 99% | 97% | +0.9c / 99% | 92% |
| KXTRUMPACTD | 4 | $74 | +1.8c / 98% | 98% | +3.1c / 99% | 99% | +4.8c / 96% | 81% |
| KXTRUMPAPPROVE | 150 | $47 | +0.6c / 98% | 97% | +0.8c / 98% | 95% | +1.3c / 95% | 88% |
| KXTSAD | 33 | $37 | +1.1c / 98% | 97% | +1.4c / 98% | 91% | +1.9c / 97% | 81% |
| KXTSAW | 8 | $143 | +0.6c / 98% | 98% | +0.6c / 99% | 99% | +0.9c / 99% | 93% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 344 | $+55.17 (+1.6%) | $+149.58 (+1.8%) | $+136.39 (+1.6%) | $+282.55 (+1.7%) | $+256.84 (+1.6%) | $+416.90 (+1.2%) | $+330.04 (+1.1%) |
| KXTSAD | 32 | $+1.55 (+0.5%) | $+3.33 (+0.4%) | $+12.79 (+1.6%) | $-2.94 (-0.2%) | $+21.30 (+1.5%) | $-37.07 (-1.2%) | $+47.87 (+1.8%) |
| KXTRUMPAPPROVE | 143 | $-7.21 (-0.5%) | $-22.35 (-0.6%) | $-17.68 (-0.5%) | $-64.75 (-0.9%) | $-0.84 (-0.0%) | $-200.21 (-1.5%) | $+42.02 (+0.3%) |
| KXDIESELD | 121 | $-86.87 (-7.4%) | $-216.08 (-7.3%) | $-215.78 (-7.3%) | $-433.91 (-7.3%) | $-442.42 (-7.4%) | $-874.12 (-7.3%) | $-852.60 (-7.2%) |
| KXTSAW | 8 | $-5.12 (-6.6%) | $-11.77 (-6.0%) | $-11.77 (-6.0%) | $-23.93 (-6.1%) | $-23.95 (-6.1%) | $-50.94 (-6.4%) | $-52.56 (-7.0%) |
| KXRAIN (storm filter) | 145 | $+19.87 (+1.4%) | $+55.21 (+1.6%) | $+49.79 (+1.4%) | $+108.84 (+1.5%) | $+120.73 (+1.8%) | $+189.93 (+1.3%) | $+242.37 (+1.9%) |
| KXRT | 16 | $-5.80 (-3.7%) | $-13.71 (-3.5%) | $-13.20 (-3.4%) | $-27.51 (-3.5%) | $-17.94 (-2.3%) | $-55.33 (-3.5%) | $+1.00 (+0.1%) |
| KXBBSINGLE | 5 | $+3.03 (+6.2%) | $+6.91 (+5.7%) | $+7.75 (+6.4%) | $+12.83 (+5.2%) | $+14.89 (+6.8%) | $+24.02 (+5.4%) | $+15.31 (+6.5%) |
| KXTRUMPACTD | 4 | $-5.14 (-13.1%) | $-13.02 (-13.3%) | $-13.40 (-13.6%) | $-26.28 (-13.3%) | $-26.68 (-13.4%) | $-63.95 (-16.7%) | $-19.81 (-6.1%) |
| KXALBUMEQUIV | 14 | $+5.13 (+3.8%) | $+13.11 (+3.8%) | $+13.34 (+3.9%) | $+25.66 (+3.8%) | $+26.65 (+4.0%) | $+49.03 (+3.9%) | $+52.57 (+4.0%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 835 | $-44.47 (-0.5%) | $-96.47 (-0.5%) | $-99.45 (-0.5%) | $-246.71 (-0.6%) | $-168.69 (-0.4%) | $-798.70 (-1.0%) | $-390.25 (-0.5%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 832 | 738 | $-25.39 | -0.3% |
| 12h before close | 433 | 386 | $-12.45 | -0.3% |
| 6h before close | 295 | 266 | $-72.68 | -2.5% |
| 2h before close | 149 | 133 | $-57.10 | -4.0% |

Only bets logged after Dec 5 with all three checkpoints (832 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 777 | 690 | $+9.15 | +0.1% |
| Price 80-95c only | 330 | 300 | $+61.51 | +1.9% |
| Rain: 'no rain' only | 621 | 552 | $-24.54 | -0.4% |
| One bet per event on clustered markets | 643 | 566 | $+14.67 | +0.2% |
| All three filters | 211 | 188 | $+6.38 | +0.3% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
