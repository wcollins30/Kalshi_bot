# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-08T18:32+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 124 (25 open, 99 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 14 | $970 | +0.7c / 98% | 98% | +0.7c / 99% | 98% | +0.8c / 100% | 95% |
| KXRAIN | 47 | $73 | +0.8c / 98% | 97% | +0.9c / 98% | 95% | +1.1c / 96% | 86% |
| KXRAIN (storm filter) | 22 | $94 | +0.7c / 98% | 96% | +0.8c / 99% | 94% | +1.0c / 99% | 91% |
| KXRT | 2 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPACTD | 1 | $74 | +0.7c / 97% | 97% | +0.7c / 99% | 99% | +2.7c / 100% | 100% |
| KXTRUMPAPPROVE | 28 | $46 | +0.6c / 98% | 96% | +0.7c / 99% | 93% | +1.0c / 100% | 84% |
| KXTSAD | 7 | $19 | +0.9c / 97% | 94% | +1.2c / 99% | 90% | +1.5c / 100% | 82% |
| KXTSAW | 2 | $196 | +0.8c / 98% | 98% | +0.8c / 99% | 99% | +0.8c / 100% | 100% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 38 | $-9.92 (-2.7%) | $-25.57 (-2.7%) | $-23.99 (-2.6%) | $-57.62 (-3.1%) | $-47.55 (-2.6%) | $-136.81 (-3.7%) | $-136.62 (-4.1%) |
| KXTSAD | 7 | $-16.09 (-23.6%) | $-39.44 (-23.1%) | $-34.15 (-20.7%) | $-81.16 (-23.4%) | $-50.04 (-15.8%) | $-163.99 (-23.5%) | $-41.93 (-7.3%) |
| KXTRUMPAPPROVE | 25 | $-3.85 (-1.6%) | $-10.26 (-1.7%) | $-10.55 (-1.8%) | $-22.60 (-1.8%) | $-8.49 (-0.7%) | $-51.01 (-2.0%) | $+13.02 (+0.6%) |
| KXDIESELD | 8 | $+9.80 (+12.7%) | $+25.08 (+12.8%) | $+25.07 (+12.8%) | $+50.49 (+12.7%) | $+49.43 (+12.7%) | $+100.26 (+12.6%) | $+92.23 (+12.5%) |
| KXTSAW | 2 | $-9.97 (-49.9%) | $-24.18 (-49.2%) | $-24.18 (-49.2%) | $-49.06 (-49.5%) | $-49.06 (-49.5%) | $-98.09 (-49.3%) | $-98.11 (-49.3%) |
| KXRAIN (storm filter) | 15 | $-16.93 (-11.7%) | $-44.71 (-12.2%) | $-45.86 (-12.9%) | $-88.55 (-12.0%) | $-76.78 (-11.2%) | $-181.33 (-12.2%) | $-120.57 (-9.0%) |
| KXRT | 2 | $+1.50 (+7.7%) | $+3.84 (+7.8%) | $+3.84 (+7.8%) | $+7.72 (+7.8%) | $+7.72 (+7.8%) | $+15.46 (+7.8%) | $+15.46 (+7.8%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 1 | $+1.13 (+11.4%) | $+2.78 (+11.5%) | $+2.78 (+11.5%) | $+5.67 (+11.5%) | $+5.66 (+11.5%) | $+9.06 (+9.1%) | $+11.43 (+11.5%) |
| **All** | 99 | $-44.15 (-4.6%) | $-112.00 (-4.6%) | $-106.58 (-4.5%) | $-234.26 (-4.8%) | $-168.21 (-3.6%) | $-505.13 (-5.1%) | $-264.13 (-3.1%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 99 | 86 | $-44.15 | -4.6% |
| 12h before close | 55 | 47 | $-29.76 | -5.6% |
| 6h before close | 42 | 34 | $-52.64 | -12.9% |
| 2h before close | 17 | 13 | $-32.48 | -19.7% |

Only bets logged after Dec 5 with all three checkpoints (99 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 171 | 157 | $+46.27 | +2.8% |
| Price 80-95c only | 74 | 68 | $+20.03 | +2.8% |
| Rain: 'no rain' only | 128 | 118 | $+43.57 | +3.5% |
| One bet per event on clustered markets | 135 | 123 | $+42.92 | +3.3% |
| All three filters | 40 | 36 | $+4.12 | +1.1% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
