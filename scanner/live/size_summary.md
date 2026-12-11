# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-11T09:47+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 236 (71 open, 165 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 23 | $940 | +0.7c / 98% | 98% | +0.7c / 99% | 98% | +0.8c / 100% | 97% |
| KXRAIN | 100 | $85 | +0.9c / 98% | 97% | +1.1c / 98% | 93% | +1.4c / 97% | 83% |
| KXRAIN (storm filter) | 51 | $124 | +0.7c / 98% | 96% | +0.8c / 99% | 95% | +0.9c / 99% | 92% |
| KXRT | 2 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPACTD | 1 | $74 | +0.7c / 97% | 97% | +0.7c / 99% | 99% | +2.7c / 100% | 100% |
| KXTRUMPAPPROVE | 46 | $62 | +0.6c / 98% | 96% | +0.9c / 98% | 93% | +1.2c / 98% | 86% |
| KXTSAD | 10 | $36 | +0.9c / 98% | 96% | +1.2c / 99% | 88% | +1.5c / 100% | 80% |
| KXTSAW | 2 | $196 | +0.8c / 98% | 98% | +0.8c / 99% | 99% | +0.8c / 100% | 100% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 61 | $-8.02 (-1.4%) | $-14.42 (-1.0%) | $-17.51 (-1.2%) | $-18.65 (-0.6%) | $-19.68 (-0.7%) | $-53.15 (-0.9%) | $-149.67 (-2.9%) |
| KXTSAD | 9 | $-14.79 (-17.0%) | $-35.96 (-16.3%) | $-30.68 (-14.3%) | $-74.31 (-16.7%) | $-43.08 (-10.4%) | $-150.57 (-16.8%) | $-27.96 (-3.6%) |
| KXTRUMPAPPROVE | 41 | $-0.51 (-0.1%) | $-2.94 (-0.3%) | $-2.99 (-0.3%) | $-14.32 (-0.7%) | $+11.03 (+0.6%) | $-52.70 (-1.3%) | $+73.12 (+2.1%) |
| KXDIESELD | 18 | $+10.80 (+6.2%) | $+28.05 (+6.4%) | $+28.04 (+6.4%) | $+55.95 (+6.3%) | $+54.53 (+6.2%) | $+111.20 (+6.2%) | $+104.30 (+6.0%) |
| KXTSAW | 2 | $-9.97 (-49.9%) | $-24.18 (-49.2%) | $-24.18 (-49.2%) | $-49.06 (-49.5%) | $-49.06 (-49.5%) | $-98.09 (-49.3%) | $-98.11 (-49.3%) |
| KXRAIN (storm filter) | 30 | $-23.93 (-8.2%) | $-61.46 (-8.4%) | $-61.80 (-8.6%) | $-121.21 (-8.2%) | $-109.38 (-7.7%) | $-251.35 (-8.4%) | $-200.26 (-7.3%) |
| KXRT | 2 | $+1.50 (+7.7%) | $+3.84 (+7.8%) | $+3.84 (+7.8%) | $+7.72 (+7.8%) | $+7.72 (+7.8%) | $+15.46 (+7.8%) | $+15.46 (+7.8%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 1 | $+1.13 (+11.4%) | $+2.78 (+11.5%) | $+2.78 (+11.5%) | $+5.67 (+11.5%) | $+5.66 (+11.5%) | $+9.06 (+9.1%) | $+11.43 (+11.5%) |
| **All** | 165 | $-43.61 (-2.7%) | $-103.83 (-2.6%) | $-102.04 (-2.6%) | $-207.36 (-2.6%) | $-141.36 (-1.8%) | $-468.82 (-2.9%) | $-270.73 (-1.9%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 165 | 145 | $-43.61 | -2.7% |
| 12h before close | 96 | 84 | $-32.25 | -3.5% |
| 6h before close | 71 | 61 | $-54.17 | -7.9% |
| 2h before close | 26 | 22 | $-27.62 | -11.0% |

Only bets logged after Dec 5 with all three checkpoints (165 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 222 | 203 | $+53.81 | +2.5% |
| Price 80-95c only | 98 | 89 | $+19.35 | +2.1% |
| Rain: 'no rain' only | 177 | 162 | $+46.01 | +2.7% |
| One bet per event on clustered markets | 172 | 156 | $+47.48 | +2.8% |
| All three filters | 55 | 49 | $+2.65 | +0.5% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
