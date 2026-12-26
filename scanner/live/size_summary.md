# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-26T14:32+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 776 (40 open, 736 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 14 | $99 | +0.4c / 98% | 98% | +0.4c / 95% | 96% | +0.4c / 90% | 94% |
| KXBBSINGLE | 5 | $16 | +0.8c / 98% | 97% | +1.2c / 98% | 87% | +1.4c / 89% | 47% |
| KXDIESELD | 113 | $960 | +0.6c / 98% | 98% | +0.6c / 99% | 98% | +0.7c / 99% | 98% |
| KXRAIN | 323 | $89 | +0.9c / 98% | 97% | +1.0c / 99% | 94% | +1.3c / 98% | 87% |
| KXRAIN (storm filter) | 135 | $141 | +0.7c / 98% | 96% | +0.7c / 99% | 93% | +0.9c / 99% | 89% |
| KXRT | 9 | $738 | +0.6c / 98% | 99% | +0.6c / 99% | 99% | +0.7c / 99% | 99% |
| KXTRUMPACTD | 4 | $74 | +1.8c / 98% | 98% | +3.1c / 99% | 99% | +4.8c / 96% | 81% |
| KXTRUMPAPPROVE | 136 | $47 | +0.6c / 98% | 97% | +0.8c / 98% | 95% | +1.3c / 95% | 87% |
| KXTSAD | 29 | $36 | +1.1c / 98% | 97% | +1.5c / 98% | 90% | +2.0c / 96% | 80% |
| KXTSAW | 5 | $143 | +0.7c / 98% | 98% | +0.7c / 99% | 99% | +0.8c / 100% | 100% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 313 | $+92.26 (+3.0%) | $+239.66 (+3.1%) | $+227.76 (+3.0%) | $+469.29 (+3.0%) | $+435.24 (+2.9%) | $+810.50 (+2.6%) | $+664.11 (+2.4%) |
| KXTSAD | 29 | $-1.30 (-0.5%) | $-3.91 (-0.5%) | $+5.51 (+0.8%) | $-17.37 (-1.2%) | $+6.61 (+0.5%) | $-64.58 (-2.3%) | $+18.71 (+0.8%) |
| KXTRUMPAPPROVE | 133 | $-13.99 (-1.1%) | $-39.26 (-1.2%) | $-34.88 (-1.1%) | $-97.84 (-1.5%) | $-36.83 (-0.6%) | $-257.27 (-2.0%) | $-27.33 (-0.2%) |
| KXDIESELD | 95 | $-7.45 (-0.8%) | $-14.08 (-0.6%) | $-13.78 (-0.6%) | $-27.03 (-0.6%) | $-35.45 (-0.8%) | $-57.45 (-0.6%) | $-35.55 (-0.4%) |
| KXTSAW | 5 | $-6.70 (-13.8%) | $-15.68 (-12.8%) | $-15.68 (-12.8%) | $-31.91 (-12.9%) | $-31.92 (-12.9%) | $-63.96 (-12.8%) | $-63.51 (-12.8%) |
| KXRAIN (storm filter) | 126 | $+39.29 (+3.2%) | $+101.72 (+3.3%) | $+94.92 (+3.2%) | $+203.06 (+3.3%) | $+209.33 (+3.6%) | $+384.66 (+3.1%) | $+440.04 (+3.9%) |
| KXRT | 9 | $-4.97 (-5.7%) | $-11.37 (-5.1%) | $-11.71 (-5.3%) | $-23.46 (-5.3%) | $-22.83 (-5.1%) | $-47.79 (-5.3%) | $-44.98 (-5.0%) |
| KXBBSINGLE | 5 | $+3.03 (+6.2%) | $+6.91 (+5.7%) | $+7.75 (+6.4%) | $+12.83 (+5.2%) | $+14.89 (+6.8%) | $+24.02 (+5.4%) | $+15.31 (+6.5%) |
| KXTRUMPACTD | 4 | $-5.14 (-13.1%) | $-13.02 (-13.3%) | $-13.40 (-13.6%) | $-26.28 (-13.3%) | $-26.68 (-13.4%) | $-63.95 (-16.7%) | $-19.81 (-6.1%) |
| KXALBUMEQUIV | 14 | $+5.13 (+3.8%) | $+13.11 (+3.8%) | $+13.34 (+3.9%) | $+25.66 (+3.8%) | $+26.65 (+4.0%) | $+49.03 (+3.9%) | $+52.57 (+4.0%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 736 | $+81.08 (+1.1%) | $+216.40 (+1.2%) | $+212.15 (+1.2%) | $+389.68 (+1.1%) | $+441.74 (+1.3%) | $+516.25 (+0.7%) | $+803.10 (+1.2%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 733 | 662 | $+100.16 | +1.4% |
| 12h before close | 383 | 345 | $+12.98 | +0.4% |
| 6h before close | 261 | 235 | $-61.18 | -2.4% |
| 2h before close | 137 | 122 | $-52.37 | -4.0% |

Only bets logged after Dec 5 with all three checkpoints (733 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 697 | 629 | $+115.28 | +1.7% |
| Price 80-95c only | 297 | 273 | $+82.30 | +2.9% |
| Rain: 'no rain' only | 549 | 497 | $+79.43 | +1.5% |
| One bet per event on clustered markets | 570 | 512 | $+126.85 | +2.3% |
| All three filters | 181 | 164 | $+30.96 | +1.8% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
