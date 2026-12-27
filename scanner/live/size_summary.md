# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-27T13:04+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 815 (51 open, 764 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 14 | $99 | +0.4c / 98% | 98% | +0.4c / 95% | 96% | +0.4c / 90% | 94% |
| KXBBSINGLE | 5 | $16 | +0.8c / 98% | 97% | +1.2c / 98% | 87% | +1.4c / 89% | 47% |
| KXDIESELD | 117 | $960 | +0.6c / 98% | 98% | +0.6c / 99% | 98% | +0.6c / 99% | 98% |
| KXRAIN | 341 | $88 | +0.9c / 98% | 97% | +1.0c / 99% | 94% | +1.3c / 98% | 87% |
| KXRAIN (storm filter) | 145 | $151 | +0.7c / 98% | 96% | +0.7c / 99% | 94% | +0.9c / 99% | 90% |
| KXRT | 9 | $738 | +0.6c / 98% | 99% | +0.6c / 99% | 99% | +0.7c / 99% | 99% |
| KXTRUMPACTD | 4 | $74 | +1.8c / 98% | 98% | +3.1c / 99% | 99% | +4.8c / 96% | 81% |
| KXTRUMPAPPROVE | 139 | $47 | +0.6c / 98% | 97% | +0.8c / 98% | 95% | +1.3c / 95% | 87% |
| KXTSAD | 31 | $36 | +1.1c / 98% | 97% | +1.5c / 98% | 91% | +2.0c / 97% | 80% |
| KXTSAW | 7 | $143 | +0.6c / 98% | 98% | +0.6c / 99% | 99% | +0.7c / 100% | 99% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 322 | $+106.94 (+3.4%) | $+276.20 (+3.5%) | $+264.83 (+3.4%) | $+540.68 (+3.4%) | $+511.05 (+3.4%) | $+941.43 (+3.0%) | $+790.82 (+2.8%) |
| KXTSAD | 29 | $-1.30 (-0.5%) | $-3.91 (-0.5%) | $+5.51 (+0.8%) | $-17.37 (-1.2%) | $+6.61 (+0.5%) | $-64.58 (-2.3%) | $+18.71 (+0.8%) |
| KXTRUMPAPPROVE | 136 | $-13.45 (-1.0%) | $-37.96 (-1.1%) | $-33.27 (-1.0%) | $-95.64 (-1.4%) | $-32.36 (-0.5%) | $-253.69 (-2.0%) | $-17.49 (-0.1%) |
| KXDIESELD | 103 | $-19.03 (-1.9%) | $-43.87 (-1.7%) | $-43.57 (-1.7%) | $-87.07 (-1.7%) | $-95.49 (-1.9%) | $-176.99 (-1.7%) | $-155.09 (-1.5%) |
| KXTSAW | 5 | $-6.70 (-13.8%) | $-15.68 (-12.8%) | $-15.68 (-12.8%) | $-31.91 (-12.9%) | $-31.92 (-12.9%) | $-63.96 (-12.8%) | $-63.51 (-12.8%) |
| KXRAIN (storm filter) | 134 | $+49.79 (+3.8%) | $+127.99 (+3.9%) | $+122.57 (+3.8%) | $+255.22 (+3.9%) | $+267.08 (+4.3%) | $+485.57 (+3.6%) | $+537.74 (+4.5%) |
| KXRT | 9 | $-4.97 (-5.7%) | $-11.37 (-5.1%) | $-11.71 (-5.3%) | $-23.46 (-5.3%) | $-22.83 (-5.1%) | $-47.79 (-5.3%) | $-44.98 (-5.0%) |
| KXBBSINGLE | 5 | $+3.03 (+6.2%) | $+6.91 (+5.7%) | $+7.75 (+6.4%) | $+12.83 (+5.2%) | $+14.89 (+6.8%) | $+24.02 (+5.4%) | $+15.31 (+6.5%) |
| KXTRUMPACTD | 4 | $-5.14 (-13.1%) | $-13.02 (-13.3%) | $-13.40 (-13.6%) | $-26.28 (-13.3%) | $-26.68 (-13.4%) | $-63.95 (-16.7%) | $-19.81 (-6.1%) |
| KXALBUMEQUIV | 14 | $+5.13 (+3.8%) | $+13.11 (+3.8%) | $+13.34 (+3.9%) | $+25.66 (+3.8%) | $+26.65 (+4.0%) | $+49.03 (+3.9%) | $+52.57 (+4.0%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 764 | $+95.22 (+1.3%) | $+250.72 (+1.3%) | $+248.69 (+1.3%) | $+455.39 (+1.2%) | $+519.73 (+1.4%) | $+632.13 (+0.8%) | $+917.81 (+1.4%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 761 | 688 | $+114.30 | +1.5% |
| 12h before close | 400 | 361 | $+24.96 | +0.6% |
| 6h before close | 271 | 245 | $-58.36 | -2.2% |
| 2h before close | 140 | 125 | $-50.71 | -3.7% |

Only bets logged after Dec 5 with all three checkpoints (761 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 717 | 647 | $+118.92 | +1.7% |
| Price 80-95c only | 306 | 281 | $+86.41 | +2.9% |
| Rain: 'no rain' only | 568 | 514 | $+79.08 | +1.4% |
| One bet per event on clustered markets | 588 | 528 | $+130.13 | +2.3% |
| All three filters | 190 | 172 | $+35.07 | +1.9% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
