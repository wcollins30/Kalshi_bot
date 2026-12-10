# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-10T13:02+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 198 (47 open, 151 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 20 | $940 | +0.7c / 98% | 98% | +0.7c / 99% | 98% | +0.7c / 99% | 97% |
| KXRAIN | 81 | $76 | +0.9c / 98% | 97% | +1.0c / 98% | 93% | +1.3c / 97% | 82% |
| KXRAIN (storm filter) | 41 | $94 | +0.7c / 98% | 95% | +0.8c / 99% | 94% | +1.0c / 99% | 91% |
| KXRT | 2 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPACTD | 1 | $74 | +0.7c / 97% | 97% | +0.7c / 99% | 99% | +2.7c / 100% | 100% |
| KXTRUMPAPPROVE | 41 | $46 | +0.6c / 98% | 96% | +0.9c / 98% | 93% | +1.2c / 98% | 84% |
| KXTSAD | 9 | $36 | +0.8c / 98% | 95% | +1.1c / 99% | 92% | +1.3c / 100% | 86% |
| KXTSAW | 2 | $196 | +0.8c / 98% | 98% | +0.8c / 99% | 99% | +0.8c / 100% | 100% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 61 | $-8.02 (-1.4%) | $-14.42 (-1.0%) | $-17.51 (-1.2%) | $-18.65 (-0.6%) | $-19.68 (-0.7%) | $-53.15 (-0.9%) | $-149.67 (-2.9%) |
| KXTSAD | 8 | $-15.25 (-19.7%) | $-37.17 (-19.0%) | $-31.88 (-16.8%) | $-76.61 (-19.4%) | $-45.49 (-12.4%) | $-154.81 (-19.4%) | $-32.76 (-4.8%) |
| KXTRUMPAPPROVE | 32 | $+2.79 (+0.9%) | $+6.14 (+0.8%) | $+6.03 (+0.8%) | $+5.35 (+0.3%) | $+25.04 (+1.7%) | $-10.63 (-0.3%) | $+62.40 (+2.3%) |
| KXDIESELD | 14 | $+4.85 (+3.6%) | $+12.77 (+3.7%) | $+12.76 (+3.7%) | $+25.02 (+3.6%) | $+23.60 (+3.4%) | $+48.92 (+3.5%) | $+40.96 (+3.1%) |
| KXTSAW | 2 | $-9.97 (-49.9%) | $-24.18 (-49.2%) | $-24.18 (-49.2%) | $-49.06 (-49.5%) | $-49.06 (-49.5%) | $-98.09 (-49.3%) | $-98.11 (-49.3%) |
| KXRAIN (storm filter) | 30 | $-23.93 (-8.2%) | $-61.46 (-8.4%) | $-61.80 (-8.6%) | $-121.21 (-8.2%) | $-109.38 (-7.7%) | $-251.35 (-8.4%) | $-200.26 (-7.3%) |
| KXRT | 2 | $+1.50 (+7.7%) | $+3.84 (+7.8%) | $+3.84 (+7.8%) | $+7.72 (+7.8%) | $+7.72 (+7.8%) | $+15.46 (+7.8%) | $+15.46 (+7.8%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 1 | $+1.13 (+11.4%) | $+2.78 (+11.5%) | $+2.78 (+11.5%) | $+5.67 (+11.5%) | $+5.66 (+11.5%) | $+9.06 (+9.1%) | $+11.43 (+11.5%) |
| **All** | 151 | $-46.72 (-3.2%) | $-111.24 (-3.0%) | $-109.50 (-3.0%) | $-220.92 (-3.0%) | $-160.69 (-2.2%) | $-493.27 (-3.3%) | $-349.59 (-2.7%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 151 | 132 | $-46.72 | -3.2% |
| 12h before close | 86 | 75 | $-30.50 | -3.7% |
| 6h before close | 64 | 54 | $-60.75 | -9.8% |
| 2h before close | 22 | 18 | $-30.17 | -14.2% |

Only bets logged after Dec 5 with all three checkpoints (151 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 208 | 190 | $+50.70 | +2.5% |
| Price 80-95c only | 89 | 81 | $+19.94 | +2.3% |
| Rain: 'no rain' only | 163 | 149 | $+42.90 | +2.7% |
| One bet per event on clustered markets | 166 | 150 | $+40.89 | +2.5% |
| All three filters | 51 | 45 | $-1.15 | -0.2% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
