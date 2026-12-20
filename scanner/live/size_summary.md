# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-20T05:03+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 523 (46 open, 477 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 12 | $99 | +0.4c / 98% | 98% | +0.4c / 95% | 95% | +0.5c / 89% | 93% |
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 62 | $950 | +0.7c / 98% | 98% | +0.7c / 99% | 98% | +0.7c / 99% | 97% |
| KXRAIN | 222 | $100 | +0.8c / 98% | 97% | +1.0c / 99% | 95% | +1.2c / 98% | 88% |
| KXRAIN (storm filter) | 91 | $168 | +0.7c / 98% | 96% | +0.7c / 99% | 95% | +0.8c / 99% | 91% |
| KXRT | 4 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPACTD | 2 | $74 | +1.0c / 98% | 98% | +1.0c / 99% | 99% | +3.0c / 92% | 100% |
| KXTRUMPAPPROVE | 100 | $60 | +0.6c / 98% | 97% | +0.8c / 99% | 95% | +1.2c / 98% | 87% |
| KXTSAD | 22 | $37 | +1.1c / 98% | 97% | +1.5c / 99% | 91% | +2.0c / 99% | 80% |
| KXTSAW | 4 | $196 | +0.7c / 98% | 98% | +0.6c / 99% | 99% | +0.6c / 100% | 100% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 200 | $+72.95 (+3.8%) | $+193.53 (+3.9%) | $+194.92 (+4.0%) | $+384.73 (+3.9%) | $+386.31 (+4.1%) | $+682.86 (+3.5%) | $+525.40 (+3.0%) |
| KXTSAD | 19 | $-20.77 (-11.3%) | $-52.24 (-11.2%) | $-42.97 (-9.3%) | $-111.34 (-11.8%) | $-83.61 (-9.8%) | $-231.24 (-12.3%) | $-140.32 (-9.4%) |
| KXTRUMPAPPROVE | 94 | $-20.19 (-2.2%) | $-50.21 (-2.2%) | $-47.57 (-2.1%) | $-113.49 (-2.5%) | $-56.43 (-1.3%) | $-258.84 (-2.8%) | $-50.21 (-0.6%) |
| KXDIESELD | 58 | $+1.24 (+0.2%) | $+7.30 (+0.5%) | $+7.60 (+0.5%) | $+14.14 (+0.5%) | $+5.76 (+0.2%) | $+25.95 (+0.4%) | $-0.28 (-0.0%) |
| KXTSAW | 3 | $-9.79 (-32.9%) | $-23.72 (-32.2%) | $-23.72 (-32.2%) | $-48.13 (-32.5%) | $-48.13 (-32.5%) | $-96.21 (-32.3%) | $-96.24 (-32.3%) |
| KXRAIN (storm filter) | 86 | $+4.65 (+0.6%) | $+13.08 (+0.6%) | $+10.64 (+0.5%) | $+25.94 (+0.6%) | $+30.86 (+0.8%) | $+38.83 (+0.5%) | $+80.40 (+1.0%) |
| KXRT | 4 | $+3.00 (+7.7%) | $+7.68 (+7.8%) | $+7.68 (+7.8%) | $+15.44 (+7.8%) | $+15.44 (+7.8%) | $+30.70 (+7.7%) | $+31.13 (+7.8%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 2 | $+4.33 (+22.0%) | $+10.91 (+22.2%) | $+10.91 (+22.2%) | $+21.94 (+22.1%) | $+21.92 (+22.1%) | $+33.85 (+18.4%) | $+43.95 (+22.1%) |
| KXALBUMEQUIV | 7 | $+3.13 (+4.7%) | $+8.09 (+4.7%) | $+8.20 (+4.8%) | $+16.08 (+4.7%) | $+16.68 (+4.8%) | $+30.85 (+4.8%) | $+33.10 (+4.8%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 477 | $+19.65 (+0.4%) | $+67.20 (+0.6%) | $+78.47 (+0.7%) | $+108.89 (+0.5%) | $+192.43 (+0.8%) | $+61.11 (+0.1%) | $+231.43 (+0.5%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 474 | 426 | $+38.73 | +0.8% |
| 12h before close | 256 | 228 | $-18.27 | -0.7% |
| 6h before close | 171 | 151 | $-65.27 | -3.9% |
| 2h before close | 84 | 75 | $-23.09 | -2.8% |

Only bets logged after Dec 5 with all three checkpoints (474 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 478 | 432 | $+88.49 | +1.9% |
| Price 80-95c only | 203 | 188 | $+69.13 | +3.6% |
| Rain: 'no rain' only | 374 | 338 | $+52.41 | +1.4% |
| One bet per event on clustered markets | 384 | 346 | $+105.09 | +2.8% |
| All three filters | 118 | 107 | $+22.29 | +2.0% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
