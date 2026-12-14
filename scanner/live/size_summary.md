# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-14T07:47+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 337 (49 open, 288 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 7 | $101 | +0.4c / 98% | 98% | +0.4c / 98% | 99% | +0.4c / 92% | 98% |
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 33 | $970 | +0.7c / 98% | 98% | +0.7c / 99% | 99% | +0.7c / 100% | 98% |
| KXRAIN | 142 | $85 | +0.9c / 98% | 97% | +1.1c / 98% | 94% | +1.3c / 97% | 86% |
| KXRAIN (storm filter) | 62 | $124 | +0.7c / 98% | 96% | +0.8c / 99% | 95% | +0.9c / 99% | 90% |
| KXRT | 4 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPACTD | 1 | $74 | +0.7c / 97% | 97% | +0.7c / 99% | 99% | +2.7c / 100% | 100% |
| KXTRUMPAPPROVE | 69 | $63 | +0.6c / 98% | 97% | +0.9c / 99% | 94% | +1.2c / 98% | 87% |
| KXTSAD | 15 | $19 | +1.2c / 98% | 97% | +1.6c / 99% | 92% | +1.9c / 99% | 82% |
| KXTSAW | 3 | $143 | +0.6c / 98% | 98% | +0.6c / 99% | 99% | +0.6c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 118 | $+74.66 (+6.5%) | $+193.37 (+6.7%) | $+193.76 (+6.8%) | $+393.00 (+6.8%) | $+382.94 (+6.9%) | $+733.61 (+6.4%) | $+592.66 (+5.9%) |
| KXTSAD | 10 | $-10.80 (-11.2%) | $-26.46 (-10.8%) | $-19.30 (-8.1%) | $-55.65 (-11.3%) | $-30.53 (-6.9%) | $-113.57 (-11.4%) | $-15.41 (-1.9%) |
| KXTRUMPAPPROVE | 60 | $-18.67 (-3.2%) | $-46.90 (-3.2%) | $-44.46 (-3.1%) | $-104.33 (-3.5%) | $-49.60 (-1.8%) | $-220.69 (-3.8%) | $-32.17 (-0.6%) |
| KXDIESELD | 30 | $+12.79 (+4.4%) | $+33.89 (+4.6%) | $+33.88 (+4.6%) | $+67.10 (+4.5%) | $+66.12 (+4.5%) | $+133.50 (+4.5%) | $+130.12 (+4.4%) |
| KXTSAW | 2 | $-9.97 (-49.9%) | $-24.18 (-49.2%) | $-24.18 (-49.2%) | $-49.06 (-49.5%) | $-49.06 (-49.5%) | $-98.09 (-49.3%) | $-98.11 (-49.3%) |
| KXRAIN (storm filter) | 57 | $+14.91 (+2.7%) | $+37.29 (+2.7%) | $+34.72 (+2.5%) | $+76.94 (+2.7%) | $+82.85 (+3.0%) | $+142.02 (+2.5%) | $+174.59 (+3.3%) |
| KXRT | 2 | $+1.50 (+7.7%) | $+3.84 (+7.8%) | $+3.84 (+7.8%) | $+7.72 (+7.8%) | $+7.72 (+7.8%) | $+15.46 (+7.8%) | $+15.46 (+7.8%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 1 | $+1.13 (+11.4%) | $+2.78 (+11.5%) | $+2.78 (+11.5%) | $+5.67 (+11.5%) | $+5.66 (+11.5%) | $+9.06 (+9.1%) | $+11.43 (+11.5%) |
| KXALBUMEQUIV | 7 | $+3.13 (+4.7%) | $+8.09 (+4.7%) | $+8.20 (+4.8%) | $+16.08 (+4.7%) | $+16.68 (+4.8%) | $+30.85 (+4.8%) | $+33.10 (+4.8%) |
| **All** | 288 | $+68.86 (+2.5%) | $+182.18 (+2.6%) | $+189.70 (+2.7%) | $+358.32 (+2.5%) | $+433.68 (+3.2%) | $+633.47 (+2.2%) | $+812.63 (+3.2%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 288 | 261 | $+68.86 | +2.5% |
| 12h before close | 166 | 149 | $+10.57 | +0.7% |
| 6h before close | 114 | 101 | $-37.17 | -3.4% |
| 2h before close | 57 | 51 | $-9.46 | -1.7% |

Only bets logged after Dec 5 with all three checkpoints (288 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 318 | 292 | $+127.44 | +4.1% |
| Price 80-95c only | 141 | 129 | $+35.64 | +2.6% |
| Rain: 'no rain' only | 254 | 234 | $+97.00 | +3.9% |
| One bet per event on clustered markets | 252 | 232 | $+140.97 | +5.8% |
| All three filters | 87 | 79 | $+19.44 | +2.3% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
