# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-22T13:33+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 634 (59 open, 575 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 14 | $99 | +0.4c / 98% | 98% | +0.4c / 95% | 96% | +0.4c / 90% | 94% |
| KXBBSINGLE | 5 | $16 | +0.8c / 98% | 97% | +1.2c / 98% | 87% | +1.4c / 89% | 47% |
| KXDIESELD | 77 | $950 | +0.6c / 98% | 98% | +0.6c / 99% | 98% | +0.7c / 99% | 98% |
| KXRAIN | 267 | $95 | +0.9c / 98% | 98% | +1.0c / 99% | 96% | +1.2c / 98% | 89% |
| KXRAIN (storm filter) | 114 | $141 | +0.7c / 98% | 96% | +0.7c / 99% | 94% | +0.9c / 99% | 90% |
| KXRT | 9 | $738 | +0.6c / 98% | 99% | +0.6c / 99% | 99% | +0.7c / 99% | 99% |
| KXTRUMPACTD | 3 | $74 | +2.2c / 98% | 99% | +3.9c / 99% | 99% | +6.1c / 95% | 88% |
| KXTRUMPAPPROVE | 111 | $60 | +0.6c / 98% | 97% | +0.8c / 99% | 95% | +1.2c / 99% | 88% |
| KXTSAD | 26 | $37 | +1.2c / 98% | 97% | +1.6c / 99% | 89% | +2.2c / 99% | 78% |
| KXTSAW | 5 | $143 | +0.7c / 98% | 98% | +0.7c / 99% | 99% | +0.8c / 100% | 100% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 239 | $+74.94 (+3.2%) | $+196.71 (+3.4%) | $+198.75 (+3.4%) | $+389.70 (+3.3%) | $+393.29 (+3.4%) | $+683.07 (+2.9%) | $+618.55 (+2.9%) |
| KXTSAD | 25 | $-6.76 (-2.8%) | $-17.59 (-2.9%) | $-8.27 (-1.4%) | $-41.47 (-3.3%) | $-14.58 (-1.3%) | $-104.56 (-4.2%) | $-15.12 (-0.8%) |
| KXTRUMPAPPROVE | 106 | $-13.41 (-1.3%) | $-33.33 (-1.3%) | $-30.42 (-1.2%) | $-81.13 (-1.6%) | $-21.87 (-0.4%) | $-202.04 (-1.9%) | $+16.85 (+0.2%) |
| KXDIESELD | 65 | $+6.58 (+1.0%) | $+21.14 (+1.3%) | $+21.44 (+1.3%) | $+42.05 (+1.3%) | $+33.64 (+1.1%) | $+81.52 (+1.3%) | $+55.27 (+0.9%) |
| KXTSAW | 5 | $-6.70 (-13.8%) | $-15.68 (-12.8%) | $-15.68 (-12.8%) | $-31.91 (-12.9%) | $-31.92 (-12.9%) | $-63.96 (-12.8%) | $-63.51 (-12.8%) |
| KXRAIN (storm filter) | 106 | $+25.85 (+2.5%) | $+67.25 (+2.6%) | $+62.22 (+2.4%) | $+134.38 (+2.6%) | $+126.72 (+2.5%) | $+252.76 (+2.4%) | $+254.88 (+2.7%) |
| KXRT | 9 | $-4.97 (-5.7%) | $-11.37 (-5.1%) | $-11.71 (-5.3%) | $-23.46 (-5.3%) | $-22.83 (-5.1%) | $-47.79 (-5.3%) | $-44.98 (-5.0%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 2 | $+4.33 (+22.0%) | $+10.91 (+22.2%) | $+10.91 (+22.2%) | $+21.94 (+22.1%) | $+21.92 (+22.1%) | $+33.85 (+18.4%) | $+43.95 (+22.1%) |
| KXALBUMEQUIV | 14 | $+5.13 (+3.8%) | $+13.11 (+3.8%) | $+13.34 (+3.9%) | $+25.66 (+3.8%) | $+26.65 (+4.0%) | $+49.03 (+3.9%) | $+52.57 (+4.0%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 575 | $+66.09 (+1.2%) | $+183.93 (+1.3%) | $+193.36 (+1.4%) | $+339.34 (+1.2%) | $+414.65 (+1.5%) | $+486.24 (+0.9%) | $+722.96 (+1.4%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 572 | 518 | $+85.17 | +1.5% |
| 12h before close | 304 | 274 | $+14.98 | +0.5% |
| 6h before close | 206 | 184 | $-57.01 | -2.9% |
| 2h before close | 106 | 95 | $-31.99 | -3.1% |

Only bets logged after Dec 5 with all three checkpoints (572 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 556 | 504 | $+113.73 | +2.1% |
| Price 80-95c only | 238 | 221 | $+84.33 | +3.7% |
| Rain: 'no rain' only | 442 | 401 | $+65.45 | +1.5% |
| One bet per event on clustered markets | 452 | 408 | $+123.91 | +2.8% |
| All three filters | 145 | 132 | $+28.37 | +2.0% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
