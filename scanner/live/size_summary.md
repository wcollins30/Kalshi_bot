# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-17T15:47+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 443 (37 open, 406 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 7 | $101 | +0.4c / 98% | 98% | +0.4c / 98% | 99% | +0.4c / 92% | 98% |
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 53 | $952 | +0.7c / 98% | 98% | +0.7c / 99% | 99% | +0.7c / 99% | 98% |
| KXRAIN | 189 | $91 | +0.9c / 98% | 97% | +1.0c / 98% | 95% | +1.2c / 98% | 86% |
| KXRAIN (storm filter) | 78 | $151 | +0.7c / 98% | 96% | +0.8c / 99% | 95% | +0.9c / 99% | 90% |
| KXRT | 4 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPACTD | 1 | $74 | +0.7c / 97% | 97% | +0.7c / 99% | 99% | +2.7c / 100% | 100% |
| KXTRUMPAPPROVE | 86 | $63 | +0.6c / 98% | 97% | +0.8c / 99% | 94% | +1.1c / 98% | 87% |
| KXTSAD | 18 | $36 | +1.1c / 98% | 97% | +1.6c / 99% | 90% | +1.9c / 99% | 81% |
| KXTSAW | 3 | $143 | +0.6c / 98% | 98% | +0.6c / 99% | 99% | +0.6c / 99% | 99% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 170 | $+69.71 (+4.2%) | $+184.06 (+4.4%) | $+185.35 (+4.5%) | $+366.38 (+4.4%) | $+367.24 (+4.6%) | $+648.96 (+3.9%) | $+502.70 (+3.5%) |
| KXTSAD | 18 | $-23.26 (-13.3%) | $-58.55 (-13.3%) | $-49.41 (-11.3%) | $-123.56 (-13.9%) | $-92.87 (-11.4%) | $-254.97 (-14.3%) | $-149.58 (-10.3%) |
| KXTRUMPAPPROVE | 80 | $-30.12 (-3.9%) | $-75.06 (-3.8%) | $-72.66 (-3.7%) | $-162.66 (-4.1%) | $-106.89 (-2.8%) | $-341.85 (-4.4%) | $-150.48 (-2.1%) |
| KXDIESELD | 47 | $+23.77 (+5.2%) | $+62.16 (+5.4%) | $+62.46 (+5.4%) | $+124.65 (+5.4%) | $+123.67 (+5.3%) | $+249.24 (+5.3%) | $+245.86 (+5.3%) |
| KXTSAW | 3 | $-9.79 (-32.9%) | $-23.72 (-32.2%) | $-23.72 (-32.2%) | $-48.13 (-32.5%) | $-48.13 (-32.5%) | $-96.21 (-32.3%) | $-96.24 (-32.3%) |
| KXRAIN (storm filter) | 72 | $+5.34 (+0.8%) | $+13.93 (+0.8%) | $+9.61 (+0.6%) | $+28.08 (+0.8%) | $+28.13 (+0.8%) | $+43.59 (+0.6%) | $+91.14 (+1.4%) |
| KXRT | 4 | $+3.00 (+7.7%) | $+7.68 (+7.8%) | $+7.68 (+7.8%) | $+15.44 (+7.8%) | $+15.44 (+7.8%) | $+30.70 (+7.7%) | $+31.13 (+7.8%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 1 | $+1.13 (+11.4%) | $+2.78 (+11.5%) | $+2.78 (+11.5%) | $+5.67 (+11.5%) | $+5.66 (+11.5%) | $+9.06 (+9.1%) | $+11.43 (+11.5%) |
| KXALBUMEQUIV | 7 | $+3.13 (+4.7%) | $+8.09 (+4.7%) | $+8.20 (+4.8%) | $+16.08 (+4.7%) | $+16.68 (+4.8%) | $+30.85 (+4.8%) | $+33.10 (+4.8%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 406 | $+24.01 (+0.6%) | $+74.15 (+0.7%) | $+83.07 (+0.8%) | $+125.53 (+0.6%) | $+212.56 (+1.1%) | $+123.73 (+0.3%) | $+323.56 (+0.9%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 403 | 362 | $+43.09 | +1.1% |
| 12h before close | 221 | 196 | $-20.51 | -1.0% |
| 6h before close | 149 | 130 | $-75.54 | -5.2% |
| 2h before close | 73 | 65 | $-19.40 | -2.8% |

Only bets logged after Dec 5 with all three checkpoints (403 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 421 | 381 | $+92.16 | +2.3% |
| Price 80-95c only | 180 | 167 | $+66.72 | +3.9% |
| Rain: 'no rain' only | 329 | 298 | $+58.52 | +1.8% |
| One bet per event on clustered markets | 338 | 306 | $+117.68 | +3.6% |
| All three filters | 108 | 99 | $+33.66 | +3.2% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
