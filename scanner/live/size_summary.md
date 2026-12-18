# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-18T13:17+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 472 (37 open, 435 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 7 | $101 | +0.4c / 98% | 98% | +0.4c / 98% | 99% | +0.4c / 92% | 98% |
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 53 | $952 | +0.7c / 98% | 98% | +0.7c / 99% | 99% | +0.7c / 99% | 98% |
| KXRAIN | 204 | $96 | +0.9c / 98% | 97% | +1.0c / 99% | 95% | +1.2c / 98% | 87% |
| KXRAIN (storm filter) | 86 | $200 | +0.7c / 98% | 96% | +0.7c / 99% | 95% | +0.9c / 99% | 91% |
| KXRT | 4 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPACTD | 1 | $74 | +0.7c / 97% | 97% | +0.7c / 99% | 99% | +2.7c / 100% | 100% |
| KXTRUMPAPPROVE | 91 | $62 | +0.6c / 98% | 97% | +0.8c / 99% | 94% | +1.2c / 98% | 88% |
| KXTSAD | 19 | $26 | +1.1c / 98% | 97% | +1.6c / 99% | 89% | +1.9c / 99% | 78% |
| KXTSAW | 3 | $143 | +0.6c / 98% | 98% | +0.6c / 99% | 99% | +0.6c / 99% | 99% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 187 | $+72.56 (+4.0%) | $+192.12 (+4.2%) | $+193.51 (+4.3%) | $+381.90 (+4.1%) | $+383.48 (+4.3%) | $+678.01 (+3.7%) | $+522.22 (+3.2%) |
| KXTSAD | 18 | $-23.26 (-13.3%) | $-58.55 (-13.3%) | $-49.41 (-11.3%) | $-123.56 (-13.9%) | $-92.87 (-11.4%) | $-254.97 (-14.3%) | $-149.58 (-10.3%) |
| KXTRUMPAPPROVE | 86 | $-26.55 (-3.2%) | $-66.20 (-3.1%) | $-63.66 (-3.1%) | $-145.10 (-3.4%) | $-88.80 (-2.2%) | $-309.36 (-3.7%) | $-114.26 (-1.5%) |
| KXDIESELD | 47 | $+23.77 (+5.2%) | $+62.16 (+5.4%) | $+62.46 (+5.4%) | $+124.65 (+5.4%) | $+123.67 (+5.3%) | $+249.24 (+5.3%) | $+245.86 (+5.3%) |
| KXTSAW | 3 | $-9.79 (-32.9%) | $-23.72 (-32.2%) | $-23.72 (-32.2%) | $-48.13 (-32.5%) | $-48.13 (-32.5%) | $-96.21 (-32.3%) | $-96.24 (-32.3%) |
| KXRAIN (storm filter) | 78 | $+0.45 (+0.1%) | $+2.61 (+0.1%) | $-1.71 (-0.1%) | $+4.98 (+0.1%) | $+5.03 (+0.1%) | $-2.05 (-0.0%) | $+38.80 (+0.6%) |
| KXRT | 4 | $+3.00 (+7.7%) | $+7.68 (+7.8%) | $+7.68 (+7.8%) | $+15.44 (+7.8%) | $+15.44 (+7.8%) | $+30.70 (+7.7%) | $+31.13 (+7.8%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 1 | $+1.13 (+11.4%) | $+2.78 (+11.5%) | $+2.78 (+11.5%) | $+5.67 (+11.5%) | $+5.66 (+11.5%) | $+9.06 (+9.1%) | $+11.43 (+11.5%) |
| KXALBUMEQUIV | 7 | $+3.13 (+4.7%) | $+8.09 (+4.7%) | $+8.20 (+4.8%) | $+16.08 (+4.7%) | $+16.68 (+4.8%) | $+30.85 (+4.8%) | $+33.10 (+4.8%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 435 | $+25.54 (+0.6%) | $+79.75 (+0.7%) | $+88.91 (+0.8%) | $+135.51 (+0.6%) | $+223.79 (+1.1%) | $+139.63 (+0.3%) | $+326.96 (+0.8%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 432 | 388 | $+44.62 | +1.1% |
| 12h before close | 231 | 205 | $-21.45 | -1.0% |
| 6h before close | 155 | 136 | $-68.58 | -4.6% |
| 2h before close | 75 | 67 | $-17.81 | -2.5% |

Only bets logged after Dec 5 with all three checkpoints (432 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 444 | 402 | $+98.58 | +2.3% |
| Price 80-95c only | 190 | 176 | $+67.67 | +3.7% |
| Rain: 'no rain' only | 344 | 311 | $+54.90 | +1.6% |
| One bet per event on clustered markets | 356 | 322 | $+120.71 | +3.5% |
| All three filters | 110 | 100 | $+25.54 | +2.4% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
