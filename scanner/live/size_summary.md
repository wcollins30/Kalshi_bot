# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-12T11:02+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 270 (60 open, 210 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 27 | $945 | +0.7c / 98% | 98% | +0.7c / 99% | 98% | +0.8c / 100% | 97% |
| KXRAIN | 114 | $85 | +0.9c / 98% | 97% | +1.1c / 98% | 94% | +1.3c / 98% | 85% |
| KXRAIN (storm filter) | 57 | $126 | +0.7c / 98% | 96% | +0.8c / 99% | 95% | +0.9c / 99% | 92% |
| KXRT | 2 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPACTD | 1 | $74 | +0.7c / 97% | 97% | +0.7c / 99% | 99% | +2.7c / 100% | 100% |
| KXTRUMPAPPROVE | 54 | $62 | +0.6c / 98% | 97% | +0.8c / 98% | 94% | +1.1c / 98% | 86% |
| KXTSAD | 12 | $36 | +0.9c / 98% | 96% | +1.3c / 99% | 90% | +1.6c / 99% | 82% |
| KXTSAW | 2 | $196 | +0.8c / 98% | 98% | +0.8c / 99% | 99% | +0.8c / 100% | 100% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 82 | $+27.46 (+3.4%) | $+73.86 (+3.7%) | $+73.50 (+3.7%) | $+155.05 (+3.9%) | $+142.49 (+3.7%) | $+262.69 (+3.3%) | $+128.51 (+1.9%) |
| KXTSAD | 10 | $-10.80 (-11.2%) | $-26.46 (-10.8%) | $-19.30 (-8.1%) | $-55.65 (-11.3%) | $-30.53 (-6.9%) | $-113.57 (-11.4%) | $-15.41 (-1.9%) |
| KXTRUMPAPPROVE | 48 | $-6.31 (-1.4%) | $-16.90 (-1.4%) | $-16.87 (-1.5%) | $-42.72 (-1.8%) | $-16.92 (-0.8%) | $-113.23 (-2.4%) | $+12.35 (+0.3%) |
| KXDIESELD | 23 | $+16.19 (+7.3%) | $+41.51 (+7.4%) | $+41.50 (+7.4%) | $+83.16 (+7.3%) | $+82.18 (+7.3%) | $+165.39 (+7.2%) | $+162.01 (+7.3%) |
| KXTSAW | 2 | $-9.97 (-49.9%) | $-24.18 (-49.2%) | $-24.18 (-49.2%) | $-49.06 (-49.5%) | $-49.06 (-49.5%) | $-98.09 (-49.3%) | $-98.11 (-49.3%) |
| KXRAIN (storm filter) | 41 | $-7.52 (-1.9%) | $-20.49 (-2.0%) | $-23.06 (-2.4%) | $-39.09 (-1.9%) | $-32.21 (-1.7%) | $-88.89 (-2.2%) | $-45.22 (-1.2%) |
| KXRT | 2 | $+1.50 (+7.7%) | $+3.84 (+7.8%) | $+3.84 (+7.8%) | $+7.72 (+7.8%) | $+7.72 (+7.8%) | $+15.46 (+7.8%) | $+15.46 (+7.8%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 1 | $+1.13 (+11.4%) | $+2.78 (+11.5%) | $+2.78 (+11.5%) | $+5.67 (+11.5%) | $+5.66 (+11.5%) | $+9.06 (+9.1%) | $+11.43 (+11.5%) |
| **All** | 210 | $+11.86 (+0.6%) | $+34.42 (+0.7%) | $+38.67 (+0.8%) | $+65.93 (+0.6%) | $+110.23 (+1.1%) | $+40.14 (+0.2%) | $+171.98 (+1.0%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 210 | 188 | $+11.86 | +0.6% |
| 12h before close | 129 | 116 | $-4.64 | -0.4% |
| 6h before close | 92 | 81 | $-41.59 | -4.7% |
| 2h before close | 45 | 40 | $-16.24 | -3.7% |

Only bets logged after Dec 5 with all three checkpoints (210 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 256 | 235 | $+92.87 | +3.7% |
| Price 80-95c only | 113 | 103 | $+25.42 | +2.3% |
| Rain: 'no rain' only | 205 | 189 | $+81.92 | +4.1% |
| One bet per event on clustered markets | 200 | 183 | $+92.52 | +4.8% |
| All three filters | 64 | 58 | $+13.65 | +2.2% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
