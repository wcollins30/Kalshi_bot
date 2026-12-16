# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-16T17:47+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 408 (46 open, 362 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 7 | $101 | +0.4c / 98% | 98% | +0.4c / 98% | 99% | +0.4c / 92% | 98% |
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 47 | $950 | +0.7c / 98% | 98% | +0.7c / 99% | 99% | +0.7c / 100% | 98% |
| KXRAIN | 172 | $91 | +0.9c / 98% | 97% | +1.0c / 98% | 94% | +1.3c / 98% | 86% |
| KXRAIN (storm filter) | 72 | $141 | +0.7c / 98% | 96% | +0.8c / 99% | 94% | +0.9c / 99% | 90% |
| KXRT | 4 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPACTD | 1 | $74 | +0.7c / 97% | 97% | +0.7c / 99% | 99% | +2.7c / 100% | 100% |
| KXTRUMPAPPROVE | 80 | $64 | +0.6c / 98% | 97% | +0.8c / 99% | 94% | +1.1c / 98% | 88% |
| KXTSAD | 18 | $36 | +1.1c / 98% | 97% | +1.6c / 99% | 90% | +1.9c / 99% | 81% |
| KXTSAW | 3 | $143 | +0.6c / 98% | 98% | +0.6c / 99% | 99% | +0.6c / 99% | 99% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 145 | $+86.27 (+6.1%) | $+223.94 (+6.3%) | $+226.44 (+6.4%) | $+448.50 (+6.3%) | $+436.85 (+6.4%) | $+816.66 (+5.8%) | $+641.09 (+5.2%) |
| KXTSAD | 18 | $-23.26 (-13.3%) | $-58.55 (-13.3%) | $-49.41 (-11.3%) | $-123.56 (-13.9%) | $-92.87 (-11.4%) | $-254.97 (-14.3%) | $-149.58 (-10.3%) |
| KXTRUMPAPPROVE | 75 | $-32.06 (-4.4%) | $-79.91 (-4.3%) | $-77.50 (-4.3%) | $-172.20 (-4.7%) | $-116.72 (-3.3%) | $-359.91 (-4.9%) | $-170.31 (-2.6%) |
| KXDIESELD | 43 | $+16.45 (+3.9%) | $+43.89 (+4.2%) | $+43.88 (+4.2%) | $+87.82 (+4.1%) | $+86.84 (+4.1%) | $+175.20 (+4.1%) | $+171.82 (+4.1%) |
| KXTSAW | 3 | $-9.79 (-32.9%) | $-23.72 (-32.2%) | $-23.72 (-32.2%) | $-48.13 (-32.5%) | $-48.13 (-32.5%) | $-96.21 (-32.3%) | $-96.24 (-32.3%) |
| KXRAIN (storm filter) | 62 | $+11.28 (+1.9%) | $+27.68 (+1.8%) | $+25.13 (+1.7%) | $+56.69 (+1.8%) | $+61.69 (+2.1%) | $+100.87 (+1.6%) | $+160.05 (+2.9%) |
| KXRT | 4 | $+3.00 (+7.7%) | $+7.68 (+7.8%) | $+7.68 (+7.8%) | $+15.44 (+7.8%) | $+15.44 (+7.8%) | $+30.70 (+7.7%) | $+31.13 (+7.8%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 1 | $+1.13 (+11.4%) | $+2.78 (+11.5%) | $+2.78 (+11.5%) | $+5.67 (+11.5%) | $+5.66 (+11.5%) | $+9.06 (+9.1%) | $+11.43 (+11.5%) |
| KXALBUMEQUIV | 7 | $+3.13 (+4.7%) | $+8.09 (+4.7%) | $+8.20 (+4.8%) | $+16.08 (+4.7%) | $+16.68 (+4.8%) | $+30.85 (+4.8%) | $+33.10 (+4.8%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 362 | $+37.25 (+1.1%) | $+104.66 (+1.2%) | $+116.26 (+1.3%) | $+189.89 (+1.1%) | $+269.07 (+1.6%) | $+256.61 (+0.7%) | $+436.99 (+1.4%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 359 | 323 | $+56.33 | +1.6% |
| 12h before close | 208 | 184 | $-22.25 | -1.1% |
| 6h before close | 143 | 124 | $-82.56 | -5.9% |
| 2h before close | 69 | 61 | $-23.09 | -3.5% |

Only bets logged after Dec 5 with all three checkpoints (359 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 387 | 351 | $+99.46 | +2.6% |
| Price 80-95c only | 167 | 154 | $+52.31 | +3.3% |
| Rain: 'no rain' only | 304 | 277 | $+78.33 | +2.7% |
| One bet per event on clustered markets | 308 | 280 | $+126.74 | +4.2% |
| All three filters | 101 | 92 | $+24.95 | +2.6% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
