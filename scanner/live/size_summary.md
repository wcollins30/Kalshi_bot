# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-21T14:02+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 592 (53 open, 539 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 14 | $99 | +0.4c / 98% | 98% | +0.4c / 95% | 96% | +0.4c / 90% | 94% |
| KXBBSINGLE | 5 | $16 | +0.8c / 98% | 97% | +1.2c / 98% | 87% | +1.4c / 89% | 47% |
| KXDIESELD | 69 | $950 | +0.7c / 98% | 98% | +0.7c / 99% | 98% | +0.7c / 100% | 98% |
| KXRAIN | 247 | $95 | +0.9c / 98% | 97% | +1.0c / 99% | 96% | +1.2c / 98% | 88% |
| KXRAIN (storm filter) | 108 | $157 | +0.7c / 98% | 96% | +0.7c / 99% | 95% | +0.8c / 99% | 91% |
| KXRT | 9 | $738 | +0.6c / 98% | 99% | +0.6c / 99% | 99% | +0.7c / 99% | 99% |
| KXTRUMPACTD | 2 | $74 | +1.0c / 98% | 98% | +1.0c / 99% | 99% | +3.0c / 92% | 100% |
| KXTRUMPAPPROVE | 105 | $59 | +0.5c / 98% | 97% | +0.8c / 99% | 95% | +1.2c / 98% | 88% |
| KXTSAD | 25 | $37 | +1.1c / 98% | 97% | +1.5c / 99% | 91% | +2.0c / 99% | 80% |
| KXTSAW | 5 | $143 | +0.7c / 98% | 98% | +0.7c / 99% | 99% | +0.8c / 100% | 100% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 226 | $+81.93 (+3.7%) | $+214.81 (+3.9%) | $+216.94 (+3.9%) | $+426.91 (+3.8%) | $+430.14 (+4.0%) | $+763.34 (+3.4%) | $+628.17 (+3.2%) |
| KXTSAD | 19 | $-20.77 (-11.3%) | $-52.24 (-11.2%) | $-42.97 (-9.3%) | $-111.34 (-11.8%) | $-83.61 (-9.8%) | $-231.24 (-12.3%) | $-140.32 (-9.4%) |
| KXTRUMPAPPROVE | 100 | $-17.74 (-1.8%) | $-44.10 (-1.8%) | $-41.23 (-1.7%) | $-101.95 (-2.1%) | $-43.76 (-0.9%) | $-238.33 (-2.4%) | $-26.86 (-0.3%) |
| KXDIESELD | 65 | $+6.58 (+1.0%) | $+21.14 (+1.3%) | $+21.44 (+1.3%) | $+42.05 (+1.3%) | $+33.64 (+1.1%) | $+81.52 (+1.3%) | $+55.27 (+0.9%) |
| KXTSAW | 5 | $-6.70 (-13.8%) | $-15.68 (-12.8%) | $-15.68 (-12.8%) | $-31.91 (-12.9%) | $-31.92 (-12.9%) | $-63.96 (-12.8%) | $-63.51 (-12.8%) |
| KXRAIN (storm filter) | 102 | $+20.61 (+2.1%) | $+53.79 (+2.1%) | $+48.76 (+2.0%) | $+107.18 (+2.1%) | $+99.95 (+2.1%) | $+199.19 (+2.0%) | $+211.13 (+2.3%) |
| KXRT | 4 | $+3.00 (+7.7%) | $+7.68 (+7.8%) | $+7.68 (+7.8%) | $+15.44 (+7.8%) | $+15.44 (+7.8%) | $+30.70 (+7.7%) | $+31.13 (+7.8%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 2 | $+4.33 (+22.0%) | $+10.91 (+22.2%) | $+10.91 (+22.2%) | $+21.94 (+22.1%) | $+21.92 (+22.1%) | $+33.85 (+18.4%) | $+43.95 (+22.1%) |
| KXALBUMEQUIV | 12 | $+4.21 (+3.6%) | $+10.72 (+3.6%) | $+10.95 (+3.7%) | $+20.93 (+3.7%) | $+21.72 (+3.8%) | $+39.88 (+3.7%) | $+42.76 (+3.8%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 539 | $+56.55 (+1.1%) | $+159.81 (+1.2%) | $+169.58 (+1.3%) | $+292.83 (+1.1%) | $+367.15 (+1.4%) | $+419.31 (+0.8%) | $+586.22 (+1.2%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 536 | 486 | $+75.63 | +1.5% |
| 12h before close | 284 | 254 | $-17.68 | -0.6% |
| 6h before close | 191 | 169 | $-74.18 | -4.0% |
| 2h before close | 94 | 83 | $-38.35 | -4.2% |

Only bets logged after Dec 5 with all three checkpoints (536 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 524 | 476 | $+109.43 | +2.2% |
| Price 80-95c only | 225 | 208 | $+70.58 | +3.3% |
| Rain: 'no rain' only | 416 | 378 | $+67.85 | +1.7% |
| One bet per event on clustered markets | 425 | 385 | $+123.76 | +3.0% |
| All three filters | 136 | 123 | $+19.64 | +1.5% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
