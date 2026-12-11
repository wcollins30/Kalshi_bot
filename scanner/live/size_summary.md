# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-11T15:02+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 241 (39 open, 202 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 26 | $950 | +0.7c / 98% | 98% | +0.7c / 99% | 98% | +0.8c / 100% | 97% |
| KXRAIN | 100 | $85 | +0.9c / 98% | 97% | +1.1c / 98% | 93% | +1.4c / 97% | 83% |
| KXRAIN (storm filter) | 51 | $124 | +0.7c / 98% | 96% | +0.8c / 99% | 95% | +0.9c / 99% | 92% |
| KXRT | 2 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPACTD | 1 | $74 | +0.7c / 97% | 97% | +0.7c / 99% | 99% | +2.7c / 100% | 100% |
| KXTRUMPAPPROVE | 48 | $62 | +0.6c / 98% | 96% | +0.9c / 98% | 92% | +1.2c / 98% | 85% |
| KXTSAD | 10 | $36 | +0.9c / 98% | 96% | +1.2c / 99% | 88% | +1.5c / 100% | 80% |
| KXTSAW | 2 | $196 | +0.8c / 98% | 98% | +0.8c / 99% | 99% | +0.8c / 100% | 100% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 81 | $+24.39 (+3.1%) | $+66.28 (+3.3%) | $+65.92 (+3.4%) | $+139.66 (+3.5%) | $+127.11 (+3.4%) | $+242.36 (+3.1%) | $+97.51 (+1.5%) |
| KXTSAD | 10 | $-10.80 (-11.2%) | $-26.46 (-10.8%) | $-19.30 (-8.1%) | $-55.65 (-11.3%) | $-30.53 (-6.9%) | $-113.57 (-11.4%) | $-15.41 (-1.9%) |
| KXTRUMPAPPROVE | 41 | $-0.51 (-0.1%) | $-2.94 (-0.3%) | $-2.99 (-0.3%) | $-14.32 (-0.7%) | $+11.03 (+0.6%) | $-52.70 (-1.3%) | $+73.12 (+2.1%) |
| KXDIESELD | 23 | $+16.19 (+7.3%) | $+41.51 (+7.4%) | $+41.50 (+7.4%) | $+83.16 (+7.3%) | $+82.18 (+7.3%) | $+165.39 (+7.2%) | $+162.01 (+7.3%) |
| KXTSAW | 2 | $-9.97 (-49.9%) | $-24.18 (-49.2%) | $-24.18 (-49.2%) | $-49.06 (-49.5%) | $-49.06 (-49.5%) | $-98.09 (-49.3%) | $-98.11 (-49.3%) |
| KXRAIN (storm filter) | 41 | $-7.52 (-1.9%) | $-20.49 (-2.0%) | $-23.06 (-2.4%) | $-39.09 (-1.9%) | $-32.21 (-1.7%) | $-88.89 (-2.2%) | $-45.22 (-1.2%) |
| KXRT | 2 | $+1.50 (+7.7%) | $+3.84 (+7.8%) | $+3.84 (+7.8%) | $+7.72 (+7.8%) | $+7.72 (+7.8%) | $+15.46 (+7.8%) | $+15.46 (+7.8%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 1 | $+1.13 (+11.4%) | $+2.78 (+11.5%) | $+2.78 (+11.5%) | $+5.67 (+11.5%) | $+5.66 (+11.5%) | $+9.06 (+9.1%) | $+11.43 (+11.5%) |
| **All** | 202 | $+14.59 (+0.7%) | $+40.80 (+0.8%) | $+44.97 (+0.9%) | $+78.94 (+0.8%) | $+122.80 (+1.3%) | $+80.34 (+0.4%) | $+201.75 (+1.2%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 202 | 181 | $+14.59 | +0.7% |
| 12h before close | 121 | 109 | $-1.94 | -0.2% |
| 6h before close | 85 | 75 | $-37.46 | -4.5% |
| 2h before close | 39 | 35 | $-12.27 | -3.3% |

Only bets logged after Dec 5 with all three checkpoints (202 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 248 | 228 | $+95.60 | +4.0% |
| Price 80-95c only | 108 | 99 | $+31.58 | +3.0% |
| Rain: 'no rain' only | 197 | 182 | $+84.65 | +4.4% |
| One bet per event on clustered markets | 198 | 181 | $+89.27 | +4.6% |
| All three filters | 64 | 58 | $+13.65 | +2.2% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
