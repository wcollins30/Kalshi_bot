# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-23T04:47+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 651 (47 open, 604 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 14 | $99 | +0.4c / 98% | 98% | +0.4c / 95% | 96% | +0.4c / 90% | 94% |
| KXBBSINGLE | 5 | $16 | +0.8c / 98% | 97% | +1.2c / 98% | 87% | +1.4c / 89% | 47% |
| KXDIESELD | 81 | $950 | +0.6c / 98% | 98% | +0.6c / 99% | 98% | +0.7c / 99% | 98% |
| KXRAIN | 271 | $93 | +0.9c / 98% | 98% | +1.0c / 99% | 95% | +1.2c / 98% | 88% |
| KXRAIN (storm filter) | 114 | $141 | +0.7c / 98% | 96% | +0.7c / 99% | 94% | +0.9c / 99% | 90% |
| KXRT | 9 | $738 | +0.6c / 98% | 99% | +0.6c / 99% | 99% | +0.7c / 99% | 99% |
| KXTRUMPACTD | 3 | $74 | +2.2c / 98% | 99% | +3.9c / 99% | 99% | +6.1c / 95% | 88% |
| KXTRUMPAPPROVE | 119 | $56 | +0.6c / 98% | 97% | +0.8c / 98% | 95% | +1.3c / 97% | 88% |
| KXTSAD | 27 | $36 | +1.2c / 98% | 97% | +1.6c / 98% | 90% | +2.1c / 97% | 79% |
| KXTSAW | 5 | $143 | +0.7c / 98% | 98% | +0.7c / 99% | 99% | +0.8c / 100% | 100% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 247 | $+84.67 (+3.5%) | $+221.30 (+3.7%) | $+223.34 (+3.7%) | $+439.30 (+3.6%) | $+442.88 (+3.8%) | $+782.53 (+3.2%) | $+718.00 (+3.3%) |
| KXTSAD | 26 | $-4.15 (-1.6%) | $-11.15 (-1.7%) | $-1.76 (-0.3%) | $-29.17 (-2.3%) | $-8.07 (-0.7%) | $-82.40 (-3.2%) | $-8.61 (-0.4%) |
| KXTRUMPAPPROVE | 112 | $-18.25 (-1.7%) | $-47.14 (-1.7%) | $-44.19 (-1.6%) | $-109.85 (-2.0%) | $-49.17 (-0.9%) | $-264.11 (-2.4%) | $-37.53 (-0.4%) |
| KXDIESELD | 72 | $-7.44 (-1.1%) | $-14.91 (-0.8%) | $-14.61 (-0.8%) | $-30.00 (-0.8%) | $-38.41 (-1.1%) | $-63.16 (-0.9%) | $-89.41 (-1.3%) |
| KXTSAW | 5 | $-6.70 (-13.8%) | $-15.68 (-12.8%) | $-15.68 (-12.8%) | $-31.91 (-12.9%) | $-31.92 (-12.9%) | $-63.96 (-12.8%) | $-63.51 (-12.8%) |
| KXRAIN (storm filter) | 108 | $+29.36 (+2.8%) | $+76.16 (+2.9%) | $+71.13 (+2.7%) | $+152.47 (+2.9%) | $+144.65 (+2.8%) | $+288.65 (+2.7%) | $+283.62 (+2.9%) |
| KXRT | 9 | $-4.97 (-5.7%) | $-11.37 (-5.1%) | $-11.71 (-5.3%) | $-23.46 (-5.3%) | $-22.83 (-5.1%) | $-47.79 (-5.3%) | $-44.98 (-5.0%) |
| KXBBSINGLE | 5 | $+3.03 (+6.2%) | $+6.91 (+5.7%) | $+7.75 (+6.4%) | $+12.83 (+5.2%) | $+14.89 (+6.8%) | $+24.02 (+5.4%) | $+15.31 (+6.5%) |
| KXTRUMPACTD | 3 | $-5.41 (-18.4%) | $-13.62 (-18.5%) | $-14.09 (-19.0%) | $-27.37 (-18.4%) | $-28.08 (-18.8%) | $-65.99 (-23.2%) | $-21.46 (-8.1%) |
| KXALBUMEQUIV | 14 | $+5.13 (+3.8%) | $+13.11 (+3.8%) | $+13.34 (+3.9%) | $+25.66 (+3.8%) | $+26.65 (+4.0%) | $+49.03 (+3.9%) | $+52.57 (+4.0%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 604 | $+56.19 (+1.0%) | $+155.93 (+1.1%) | $+165.84 (+1.1%) | $+281.23 (+0.9%) | $+353.32 (+1.2%) | $+359.86 (+0.6%) | $+607.54 (+1.1%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 601 | 543 | $+75.27 | +1.3% |
| 12h before close | 324 | 291 | $-3.14 | -0.1% |
| 6h before close | 221 | 197 | $-68.38 | -3.2% |
| 2h before close | 118 | 106 | $-31.74 | -2.8% |

Only bets logged after Dec 5 with all three checkpoints (601 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 583 | 527 | $+100.32 | +1.8% |
| Price 80-95c only | 251 | 231 | $+67.20 | +2.8% |
| Rain: 'no rain' only | 464 | 419 | $+46.95 | +1.0% |
| One bet per event on clustered markets | 474 | 427 | $+115.61 | +2.5% |
| All three filters | 153 | 138 | $+17.41 | +1.2% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
