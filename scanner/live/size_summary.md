# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-09T14:17+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 152 (31 open, 121 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 17 | $950 | +0.7c / 98% | 98% | +0.7c / 99% | 98% | +0.8c / 99% | 96% |
| KXRAIN | 60 | $73 | +0.8c / 98% | 96% | +1.0c / 98% | 94% | +1.2c / 97% | 83% |
| KXRAIN (storm filter) | 29 | $94 | +0.7c / 98% | 96% | +0.7c / 99% | 95% | +0.9c / 99% | 91% |
| KXRT | 2 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPACTD | 1 | $74 | +0.7c / 97% | 97% | +0.7c / 99% | 99% | +2.7c / 100% | 100% |
| KXTRUMPAPPROVE | 32 | $46 | +0.6c / 98% | 96% | +0.9c / 98% | 93% | +1.1c / 98% | 84% |
| KXTSAD | 8 | $36 | +0.8c / 98% | 95% | +1.1c / 99% | 91% | +1.4c / 100% | 85% |
| KXTSAW | 2 | $196 | +0.8c / 98% | 98% | +0.8c / 99% | 99% | +0.8c / 100% | 100% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 47 | $-31.29 (-6.8%) | $-73.19 (-6.4%) | $-79.73 (-7.0%) | $-134.81 (-5.9%) | $-153.24 (-6.8%) | $-280.41 (-6.2%) | $-356.49 (-8.8%) |
| KXTSAD | 7 | $-16.09 (-23.6%) | $-39.44 (-23.1%) | $-34.15 (-20.7%) | $-81.16 (-23.4%) | $-50.04 (-15.8%) | $-163.99 (-23.5%) | $-41.93 (-7.3%) |
| KXTRUMPAPPROVE | 25 | $-3.85 (-1.6%) | $-10.26 (-1.7%) | $-10.55 (-1.8%) | $-22.60 (-1.8%) | $-8.49 (-0.7%) | $-51.01 (-2.0%) | $+13.02 (+0.6%) |
| KXDIESELD | 14 | $+4.85 (+3.6%) | $+12.77 (+3.7%) | $+12.76 (+3.7%) | $+25.02 (+3.6%) | $+23.60 (+3.4%) | $+48.92 (+3.5%) | $+40.96 (+3.1%) |
| KXTSAW | 2 | $-9.97 (-49.9%) | $-24.18 (-49.2%) | $-24.18 (-49.2%) | $-49.06 (-49.5%) | $-49.06 (-49.5%) | $-98.09 (-49.3%) | $-98.11 (-49.3%) |
| KXRAIN (storm filter) | 22 | $-32.73 (-15.3%) | $-83.79 (-15.5%) | $-84.17 (-15.9%) | $-166.25 (-15.3%) | $-154.37 (-14.9%) | $-340.77 (-15.6%) | $-276.77 (-13.8%) |
| KXRT | 2 | $+1.50 (+7.7%) | $+3.84 (+7.8%) | $+3.84 (+7.8%) | $+7.72 (+7.8%) | $+7.72 (+7.8%) | $+15.46 (+7.8%) | $+15.46 (+7.8%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 1 | $+1.13 (+11.4%) | $+2.78 (+11.5%) | $+2.78 (+11.5%) | $+5.67 (+11.5%) | $+5.66 (+11.5%) | $+9.06 (+9.1%) | $+11.43 (+11.5%) |
| **All** | 121 | $-86.27 (-7.3%) | $-211.01 (-7.1%) | $-212.94 (-7.3%) | $-414.62 (-7.0%) | $-377.32 (-6.6%) | $-859.51 (-7.2%) | $-691.47 (-6.5%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 121 | 102 | $-86.27 | -7.3% |
| 12h before close | 69 | 58 | $-46.07 | -6.9% |
| 6h before close | 48 | 38 | $-70.67 | -15.1% |
| 2h before close | 19 | 15 | $-32.12 | -17.4% |

Only bets logged after Dec 5 with all three checkpoints (121 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 186 | 168 | $+19.95 | +1.1% |
| Price 80-95c only | 80 | 72 | $+7.64 | +1.0% |
| Rain: 'no rain' only | 143 | 129 | $+17.25 | +1.2% |
| One bet per event on clustered markets | 150 | 134 | $+16.60 | +1.1% |
| All three filters | 46 | 40 | $-8.27 | -1.9% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
