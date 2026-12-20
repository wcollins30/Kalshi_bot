# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-20T18:47+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 561 (60 open, 501 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 14 | $99 | +0.4c / 98% | 98% | +0.4c / 95% | 96% | +0.4c / 90% | 94% |
| KXBBSINGLE | 4 | $16 | +0.5c / 98% | 89% | +0.7c / 98% | 81% | +0.9c / 87% | 44% |
| KXDIESELD | 65 | $950 | +0.7c / 98% | 98% | +0.7c / 99% | 98% | +0.7c / 99% | 98% |
| KXRAIN | 231 | $96 | +0.9c / 98% | 97% | +1.0c / 99% | 95% | +1.2c / 98% | 88% |
| KXRAIN (storm filter) | 103 | $168 | +0.7c / 98% | 96% | +0.7c / 99% | 94% | +0.8c / 99% | 91% |
| KXRT | 9 | $738 | +0.6c / 98% | 99% | +0.6c / 99% | 99% | +0.7c / 99% | 99% |
| KXTRUMPACTD | 2 | $74 | +1.0c / 98% | 98% | +1.0c / 99% | 99% | +3.0c / 92% | 100% |
| KXTRUMPAPPROVE | 101 | $60 | +0.5c / 98% | 97% | +0.8c / 99% | 95% | +1.2c / 98% | 88% |
| KXTSAD | 24 | $37 | +1.1c / 98% | 97% | +1.5c / 99% | 89% | +1.9c / 99% | 79% |
| KXTSAW | 5 | $143 | +0.7c / 98% | 98% | +0.7c / 99% | 99% | +0.8c / 100% | 100% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 210 | $+84.35 (+4.1%) | $+221.97 (+4.3%) | $+223.36 (+4.4%) | $+441.87 (+4.3%) | $+443.53 (+4.4%) | $+795.56 (+3.9%) | $+641.13 (+3.5%) |
| KXTSAD | 19 | $-20.77 (-11.3%) | $-52.24 (-11.2%) | $-42.97 (-9.3%) | $-111.34 (-11.8%) | $-83.61 (-9.8%) | $-231.24 (-12.3%) | $-140.32 (-9.4%) |
| KXTRUMPAPPROVE | 94 | $-20.19 (-2.2%) | $-50.21 (-2.2%) | $-47.57 (-2.1%) | $-113.49 (-2.5%) | $-56.43 (-1.3%) | $-258.84 (-2.8%) | $-50.21 (-0.6%) |
| KXDIESELD | 62 | $+4.63 (+0.8%) | $+15.92 (+1.0%) | $+16.22 (+1.1%) | $+31.56 (+1.0%) | $+23.15 (+0.8%) | $+60.42 (+1.0%) | $+34.17 (+0.6%) |
| KXTSAW | 3 | $-9.79 (-32.9%) | $-23.72 (-32.2%) | $-23.72 (-32.2%) | $-48.13 (-32.5%) | $-48.13 (-32.5%) | $-96.21 (-32.3%) | $-96.24 (-32.3%) |
| KXRAIN (storm filter) | 91 | $+9.45 (+1.1%) | $+25.00 (+1.1%) | $+22.56 (+1.0%) | $+49.91 (+1.1%) | $+54.86 (+1.3%) | $+86.22 (+1.0%) | $+129.46 (+1.6%) |
| KXRT | 4 | $+3.00 (+7.7%) | $+7.68 (+7.8%) | $+7.68 (+7.8%) | $+15.44 (+7.8%) | $+15.44 (+7.8%) | $+30.70 (+7.7%) | $+31.13 (+7.8%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 2 | $+4.33 (+22.0%) | $+10.91 (+22.2%) | $+10.91 (+22.2%) | $+21.94 (+22.1%) | $+21.92 (+22.1%) | $+33.85 (+18.4%) | $+43.95 (+22.1%) |
| KXALBUMEQUIV | 12 | $+4.21 (+3.6%) | $+10.72 (+3.6%) | $+10.95 (+3.7%) | $+20.93 (+3.7%) | $+21.72 (+3.8%) | $+39.88 (+3.7%) | $+42.76 (+3.8%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 501 | $+40.32 (+0.8%) | $+118.81 (+1.0%) | $+130.20 (+1.1%) | $+212.27 (+0.9%) | $+296.08 (+1.2%) | $+264.70 (+0.5%) | $+440.33 (+1.0%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 498 | 450 | $+59.40 | +1.2% |
| 12h before close | 263 | 235 | $-15.69 | -0.6% |
| 6h before close | 176 | 156 | $-63.90 | -3.7% |
| 2h before close | 85 | 76 | $-22.72 | -2.8% |

Only bets logged after Dec 5 with all three checkpoints (498 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 497 | 451 | $+104.36 | +2.2% |
| Price 80-95c only | 212 | 197 | $+77.29 | +3.8% |
| Rain: 'no rain' only | 391 | 355 | $+64.87 | +1.7% |
| One bet per event on clustered markets | 403 | 365 | $+120.96 | +3.1% |
| All three filters | 126 | 115 | $+29.99 | +2.5% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
