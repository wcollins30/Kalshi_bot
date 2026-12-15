# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-15T02:32+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 355 (24 open, 331 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 7 | $101 | +0.4c / 98% | 98% | +0.4c / 98% | 99% | +0.4c / 92% | 98% |
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 38 | $970 | +0.7c / 98% | 98% | +0.7c / 99% | 99% | +0.7c / 99% | 98% |
| KXRAIN | 146 | $84 | +0.9c / 98% | 97% | +1.1c / 98% | 94% | +1.3c / 98% | 85% |
| KXRAIN (storm filter) | 62 | $124 | +0.7c / 98% | 96% | +0.8c / 99% | 95% | +0.9c / 99% | 90% |
| KXRT | 4 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPACTD | 1 | $74 | +0.7c / 97% | 97% | +0.7c / 99% | 99% | +2.7c / 100% | 100% |
| KXTRUMPAPPROVE | 73 | $64 | +0.6c / 98% | 97% | +0.8c / 99% | 94% | +1.1c / 98% | 87% |
| KXTSAD | 17 | $26 | +1.1c / 98% | 97% | +1.6c / 99% | 90% | +1.9c / 99% | 80% |
| KXTSAW | 3 | $143 | +0.6c / 98% | 98% | +0.6c / 99% | 99% | +0.6c / 99% | 99% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 135 | $+64.16 (+4.9%) | $+169.49 (+5.1%) | $+168.67 (+5.1%) | $+339.35 (+5.1%) | $+325.03 (+5.1%) | $+608.97 (+4.6%) | $+475.94 (+4.1%) |
| KXTSAD | 15 | $-15.11 (-10.4%) | $-38.68 (-10.5%) | $-29.54 (-8.1%) | $-83.29 (-11.2%) | $-51.80 (-7.5%) | $-172.38 (-11.6%) | $-65.24 (-5.3%) |
| KXTRUMPAPPROVE | 69 | $-23.10 (-3.5%) | $-57.95 (-3.4%) | $-55.48 (-3.3%) | $-127.71 (-3.8%) | $-72.48 (-2.2%) | $-269.25 (-4.0%) | $-80.39 (-1.3%) |
| KXDIESELD | 33 | $+16.57 (+5.2%) | $+43.42 (+5.4%) | $+43.41 (+5.4%) | $+86.37 (+5.3%) | $+85.39 (+5.3%) | $+172.39 (+5.3%) | $+169.01 (+5.2%) |
| KXTSAW | 3 | $-9.79 (-32.9%) | $-23.72 (-32.2%) | $-23.72 (-32.2%) | $-48.13 (-32.5%) | $-48.13 (-32.5%) | $-96.21 (-32.3%) | $-96.24 (-32.3%) |
| KXRAIN (storm filter) | 61 | $+10.91 (+1.8%) | $+26.75 (+1.8%) | $+24.36 (+1.7%) | $+55.04 (+1.8%) | $+60.92 (+2.1%) | $+97.76 (+1.6%) | $+159.28 (+2.9%) |
| KXRT | 4 | $+3.00 (+7.7%) | $+7.68 (+7.8%) | $+7.68 (+7.8%) | $+15.44 (+7.8%) | $+15.44 (+7.8%) | $+30.70 (+7.7%) | $+31.13 (+7.8%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 1 | $+1.13 (+11.4%) | $+2.78 (+11.5%) | $+2.78 (+11.5%) | $+5.67 (+11.5%) | $+5.66 (+11.5%) | $+9.06 (+9.1%) | $+11.43 (+11.5%) |
| KXALBUMEQUIV | 7 | $+3.13 (+4.7%) | $+8.09 (+4.7%) | $+8.20 (+4.8%) | $+16.08 (+4.7%) | $+16.68 (+4.8%) | $+30.85 (+4.8%) | $+33.10 (+4.8%) |
| KXYTVIEWSW | 2 | $-19.26 (-100.0%) | $-48.14 (-100.0%) | $-48.14 (-100.0%) | $-98.20 (-100.0%) | $-98.20 (-100.0%) | $-198.84 (-100.0%) | $-198.34 (-100.0%) |
| **All** | 331 | $+31.82 (+1.0%) | $+90.18 (+1.1%) | $+98.68 (+1.2%) | $+161.47 (+1.0%) | $+239.41 (+1.5%) | $+214.37 (+0.7%) | $+440.64 (+1.5%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 329 | 296 | $+51.08 | +1.6% |
| 12h before close | 192 | 171 | $-3.79 | -0.2% |
| 6h before close | 132 | 115 | $-66.79 | -5.2% |
| 2h before close | 66 | 59 | $-14.56 | -2.3% |

Only bets logged after Dec 5 with all three checkpoints (329 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 357 | 324 | $+94.40 | +2.7% |
| Price 80-95c only | 161 | 148 | $+46.47 | +3.0% |
| Rain: 'no rain' only | 281 | 257 | $+87.03 | +3.2% |
| One bet per event on clustered markets | 283 | 257 | $+112.54 | +4.1% |
| All three filters | 95 | 86 | $+19.11 | +2.1% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
