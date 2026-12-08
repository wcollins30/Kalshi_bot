# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-08T14:32+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 118 (33 open, 85 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 12 | $970 | +0.7c / 98% | 98% | +0.7c / 99% | 98% | +0.7c / 100% | 95% |
| KXRAIN | 47 | $73 | +0.8c / 98% | 97% | +0.9c / 98% | 95% | +1.1c / 96% | 86% |
| KXRAIN (storm filter) | 22 | $94 | +0.7c / 98% | 96% | +0.8c / 99% | 94% | +1.0c / 99% | 91% |
| KXRT | 2 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPACTD | 1 | $74 | +0.7c / 97% | 97% | +0.7c / 99% | 99% | +2.7c / 100% | 100% |
| KXTRUMPAPPROVE | 24 | $46 | +0.6c / 98% | 95% | +0.8c / 99% | 92% | +1.0c / 100% | 83% |
| KXTSAD | 7 | $19 | +0.9c / 97% | 94% | +1.2c / 99% | 90% | +1.5c / 100% | 82% |
| KXTSAW | 2 | $196 | +0.8c / 98% | 98% | +0.8c / 99% | 99% | +0.8c / 100% | 100% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 36 | $-0.44 (-0.1%) | $-1.44 (-0.2%) | $+0.14 (+0.0%) | $-9.38 (-0.5%) | $+0.70 (+0.0%) | $-39.20 (-1.1%) | $-64.74 (-2.0%) |
| KXTSAD | 7 | $-16.09 (-23.6%) | $-39.44 (-23.1%) | $-34.15 (-20.7%) | $-81.16 (-23.4%) | $-50.04 (-15.8%) | $-163.99 (-23.5%) | $-41.93 (-7.3%) |
| KXTRUMPAPPROVE | 16 | $-1.56 (-1.0%) | $-2.92 (-0.7%) | $-3.02 (-0.8%) | $-7.39 (-0.9%) | $+6.47 (+0.9%) | $-18.42 (-1.2%) | $+46.89 (+3.5%) |
| KXDIESELD | 8 | $+9.80 (+12.7%) | $+25.08 (+12.8%) | $+25.07 (+12.8%) | $+50.49 (+12.7%) | $+49.43 (+12.7%) | $+100.26 (+12.6%) | $+92.23 (+12.5%) |
| KXTSAW | 2 | $-9.97 (-49.9%) | $-24.18 (-49.2%) | $-24.18 (-49.2%) | $-49.06 (-49.5%) | $-49.06 (-49.5%) | $-98.09 (-49.3%) | $-98.11 (-49.3%) |
| KXRAIN (storm filter) | 14 | $-17.11 (-12.7%) | $-45.17 (-13.2%) | $-46.32 (-13.9%) | $-89.48 (-12.9%) | $-77.71 (-12.2%) | $-183.21 (-13.2%) | $-122.45 (-9.9%) |
| KXRT | 2 | $+1.50 (+7.7%) | $+3.84 (+7.8%) | $+3.84 (+7.8%) | $+7.72 (+7.8%) | $+7.72 (+7.8%) | $+15.46 (+7.8%) | $+15.46 (+7.8%) |
| **All** | 85 | $-33.87 (-4.1%) | $-84.23 (-4.0%) | $-78.62 (-3.8%) | $-178.26 (-4.2%) | $-112.49 (-2.8%) | $-387.19 (-4.6%) | $-172.65 (-2.3%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 85 | 74 | $-33.87 | -4.1% |
| 12h before close | 45 | 39 | $-16.96 | -3.9% |
| 6h before close | 31 | 25 | $-38.40 | -12.7% |
| 2h before close | 13 | 9 | $-33.48 | -26.7% |

Only bets logged after Dec 5 with all three checkpoints (85 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 158 | 146 | $+56.73 | +3.7% |
| Price 80-95c only | 68 | 64 | $+34.64 | +5.3% |
| Rain: 'no rain' only | 116 | 107 | $+44.37 | +3.9% |
| One bet per event on clustered markets | 130 | 119 | $+50.91 | +4.0% |
| All three filters | 39 | 35 | $+2.99 | +0.8% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
