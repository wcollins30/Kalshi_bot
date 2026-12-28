# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-28T15:17+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 851 (21 open, 830 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 14 | $99 | +0.4c / 98% | 98% | +0.4c / 95% | 96% | +0.4c / 90% | 94% |
| KXBBSINGLE | 5 | $16 | +0.8c / 98% | 97% | +1.2c / 98% | 87% | +1.4c / 89% | 47% |
| KXDIESELD | 128 | $960 | +0.6c / 98% | 98% | +0.6c / 99% | 98% | +0.7c / 99% | 98% |
| KXRAIN | 351 | $86 | +0.9c / 98% | 97% | +1.0c / 99% | 94% | +1.3c / 99% | 87% |
| KXRAIN (storm filter) | 147 | $157 | +0.7c / 98% | 96% | +0.7c / 99% | 94% | +0.9c / 99% | 90% |
| KXRT | 16 | $403 | +0.8c / 98% | 98% | +0.9c / 99% | 97% | +0.9c / 99% | 92% |
| KXTRUMPACTD | 4 | $74 | +1.8c / 98% | 98% | +3.1c / 99% | 99% | +4.8c / 96% | 81% |
| KXTRUMPAPPROVE | 143 | $47 | +0.6c / 98% | 97% | +0.8c / 98% | 95% | +1.3c / 95% | 88% |
| KXTSAD | 32 | $37 | +1.1c / 98% | 97% | +1.4c / 98% | 91% | +2.0c / 97% | 81% |
| KXTSAW | 8 | $143 | +0.6c / 98% | 98% | +0.6c / 99% | 99% | +0.9c / 99% | 93% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 344 | $+55.17 (+1.6%) | $+149.58 (+1.8%) | $+136.39 (+1.6%) | $+282.55 (+1.7%) | $+256.84 (+1.6%) | $+416.90 (+1.2%) | $+330.04 (+1.1%) |
| KXTSAD | 32 | $+1.55 (+0.5%) | $+3.33 (+0.4%) | $+12.79 (+1.6%) | $-2.94 (-0.2%) | $+21.30 (+1.5%) | $-37.07 (-1.2%) | $+47.87 (+1.8%) |
| KXTRUMPAPPROVE | 139 | $-10.98 (-0.8%) | $-31.93 (-0.9%) | $-27.25 (-0.8%) | $-83.68 (-1.2%) | $-20.10 (-0.3%) | $-231.55 (-1.7%) | $+3.47 (+0.0%) |
| KXDIESELD | 121 | $-86.87 (-7.4%) | $-216.08 (-7.3%) | $-215.78 (-7.3%) | $-433.91 (-7.3%) | $-442.42 (-7.4%) | $-874.12 (-7.3%) | $-852.60 (-7.2%) |
| KXTSAW | 8 | $-5.12 (-6.6%) | $-11.77 (-6.0%) | $-11.77 (-6.0%) | $-23.93 (-6.1%) | $-23.95 (-6.1%) | $-50.94 (-6.4%) | $-52.56 (-7.0%) |
| KXRAIN (storm filter) | 145 | $+19.87 (+1.4%) | $+55.21 (+1.6%) | $+49.79 (+1.4%) | $+108.84 (+1.5%) | $+120.73 (+1.8%) | $+189.93 (+1.3%) | $+242.37 (+1.9%) |
| KXRT | 15 | $-9.79 (-6.7%) | $-23.41 (-6.4%) | $-23.20 (-6.3%) | $-47.19 (-6.4%) | $-37.62 (-5.2%) | $-94.98 (-6.4%) | $-38.65 (-2.8%) |
| KXBBSINGLE | 5 | $+3.03 (+6.2%) | $+6.91 (+5.7%) | $+7.75 (+6.4%) | $+12.83 (+5.2%) | $+14.89 (+6.8%) | $+24.02 (+5.4%) | $+15.31 (+6.5%) |
| KXTRUMPACTD | 4 | $-5.14 (-13.1%) | $-13.02 (-13.3%) | $-13.40 (-13.6%) | $-26.28 (-13.3%) | $-26.68 (-13.4%) | $-63.95 (-16.7%) | $-19.81 (-6.1%) |
| KXALBUMEQUIV | 14 | $+5.13 (+3.8%) | $+13.11 (+3.8%) | $+13.34 (+3.9%) | $+25.66 (+3.8%) | $+26.65 (+4.0%) | $+49.03 (+3.9%) | $+52.57 (+4.0%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 830 | $-52.23 (-0.6%) | $-115.75 (-0.6%) | $-119.02 (-0.6%) | $-285.32 (-0.7%) | $-207.63 (-0.5%) | $-869.69 (-1.1%) | $-468.45 (-0.6%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 827 | 733 | $-33.15 | -0.4% |
| 12h before close | 430 | 383 | $-17.46 | -0.4% |
| 6h before close | 293 | 264 | $-77.01 | -2.7% |
| 2h before close | 148 | 132 | $-57.66 | -4.0% |

Only bets logged after Dec 5 with all three checkpoints (827 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 772 | 685 | $+1.39 | +0.0% |
| Price 80-95c only | 329 | 299 | $+60.48 | +1.9% |
| Rain: 'no rain' only | 616 | 547 | $-32.30 | -0.5% |
| One bet per event on clustered markets | 641 | 564 | $+10.50 | +0.2% |
| All three filters | 211 | 188 | $+6.38 | +0.3% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
