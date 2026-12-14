# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-14T15:32+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 346 (47 open, 299 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 7 | $101 | +0.4c / 98% | 98% | +0.4c / 98% | 99% | +0.4c / 92% | 98% |
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 38 | $970 | +0.7c / 98% | 98% | +0.7c / 99% | 99% | +0.7c / 99% | 98% |
| KXRAIN | 145 | $84 | +0.9c / 98% | 97% | +1.1c / 98% | 94% | +1.3c / 98% | 86% |
| KXRAIN (storm filter) | 62 | $124 | +0.7c / 98% | 96% | +0.8c / 99% | 95% | +0.9c / 99% | 90% |
| KXRT | 4 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPACTD | 1 | $74 | +0.7c / 97% | 97% | +0.7c / 99% | 99% | +2.7c / 100% | 100% |
| KXTRUMPAPPROVE | 69 | $63 | +0.6c / 98% | 97% | +0.9c / 99% | 94% | +1.2c / 98% | 87% |
| KXTSAD | 16 | $36 | +1.1c / 98% | 97% | +1.6c / 99% | 92% | +1.9c / 99% | 83% |
| KXTSAW | 3 | $143 | +0.6c / 98% | 98% | +0.6c / 99% | 99% | +0.6c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 118 | $+74.66 (+6.5%) | $+193.37 (+6.7%) | $+193.76 (+6.8%) | $+393.00 (+6.8%) | $+382.94 (+6.9%) | $+733.61 (+6.4%) | $+592.66 (+5.9%) |
| KXTSAD | 15 | $-15.11 (-10.4%) | $-38.68 (-10.5%) | $-29.54 (-8.1%) | $-83.29 (-11.2%) | $-51.80 (-7.5%) | $-172.38 (-11.6%) | $-65.24 (-5.3%) |
| KXTRUMPAPPROVE | 60 | $-18.67 (-3.2%) | $-46.90 (-3.2%) | $-44.46 (-3.1%) | $-104.33 (-3.5%) | $-49.60 (-1.8%) | $-220.69 (-3.8%) | $-32.17 (-0.6%) |
| KXDIESELD | 33 | $+16.57 (+5.2%) | $+43.42 (+5.4%) | $+43.41 (+5.4%) | $+86.37 (+5.3%) | $+85.39 (+5.3%) | $+172.39 (+5.3%) | $+169.01 (+5.2%) |
| KXTSAW | 3 | $-9.79 (-32.9%) | $-23.72 (-32.2%) | $-23.72 (-32.2%) | $-48.13 (-32.5%) | $-48.13 (-32.5%) | $-96.21 (-32.3%) | $-96.24 (-32.3%) |
| KXRAIN (storm filter) | 57 | $+14.91 (+2.7%) | $+37.29 (+2.7%) | $+34.72 (+2.5%) | $+76.94 (+2.7%) | $+82.85 (+3.0%) | $+142.02 (+2.5%) | $+174.59 (+3.3%) |
| KXRT | 4 | $+3.00 (+7.7%) | $+7.68 (+7.8%) | $+7.68 (+7.8%) | $+15.44 (+7.8%) | $+15.44 (+7.8%) | $+30.70 (+7.7%) | $+31.13 (+7.8%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 1 | $+1.13 (+11.4%) | $+2.78 (+11.5%) | $+2.78 (+11.5%) | $+5.67 (+11.5%) | $+5.66 (+11.5%) | $+9.06 (+9.1%) | $+11.43 (+11.5%) |
| KXALBUMEQUIV | 7 | $+3.13 (+4.7%) | $+8.09 (+4.7%) | $+8.20 (+4.8%) | $+16.08 (+4.7%) | $+16.68 (+4.8%) | $+30.85 (+4.8%) | $+33.10 (+4.8%) |
| **All** | 299 | $+70.01 (+2.4%) | $+183.79 (+2.5%) | $+193.29 (+2.7%) | $+358.60 (+2.4%) | $+440.33 (+3.1%) | $+630.67 (+2.1%) | $+819.23 (+3.1%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 299 | 271 | $+70.01 | +2.4% |
| 12h before close | 173 | 155 | $+7.29 | +0.4% |
| 6h before close | 119 | 105 | $-44.13 | -3.8% |
| 2h before close | 61 | 54 | $-16.69 | -2.8% |

Only bets logged after Dec 5 with all three checkpoints (299 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 329 | 302 | $+128.59 | +4.0% |
| Price 80-95c only | 147 | 134 | $+32.53 | +2.3% |
| Rain: 'no rain' only | 265 | 244 | $+98.15 | +3.8% |
| One bet per event on clustered markets | 263 | 242 | $+142.12 | +5.6% |
| All three filters | 93 | 84 | $+16.33 | +1.8% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
