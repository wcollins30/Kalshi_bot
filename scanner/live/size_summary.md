# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-19T10:02+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 493 (45 open, 448 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 7 | $101 | +0.4c / 98% | 98% | +0.4c / 98% | 99% | +0.4c / 92% | 98% |
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 58 | $952 | +0.7c / 98% | 98% | +0.7c / 99% | 98% | +0.7c / 99% | 97% |
| KXRAIN | 212 | $95 | +0.9c / 98% | 97% | +1.0c / 99% | 95% | +1.2c / 98% | 87% |
| KXRAIN (storm filter) | 90 | $168 | +0.7c / 98% | 96% | +0.7c / 99% | 95% | +0.9c / 99% | 91% |
| KXRT | 4 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPACTD | 2 | $74 | +1.0c / 98% | 98% | +1.0c / 99% | 99% | +3.0c / 92% | 100% |
| KXTRUMPAPPROVE | 94 | $63 | +0.6c / 98% | 97% | +0.8c / 99% | 95% | +1.2c / 98% | 88% |
| KXTSAD | 19 | $26 | +1.1c / 98% | 97% | +1.6c / 99% | 89% | +1.9c / 99% | 78% |
| KXTSAW | 3 | $143 | +0.6c / 98% | 98% | +0.6c / 99% | 99% | +0.6c / 99% | 99% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 187 | $+72.56 (+4.0%) | $+192.12 (+4.2%) | $+193.51 (+4.3%) | $+381.90 (+4.1%) | $+383.48 (+4.3%) | $+678.01 (+3.7%) | $+522.22 (+3.2%) |
| KXTSAD | 19 | $-20.77 (-11.3%) | $-52.24 (-11.2%) | $-42.97 (-9.3%) | $-111.34 (-11.8%) | $-83.61 (-9.8%) | $-231.24 (-12.3%) | $-140.32 (-9.4%) |
| KXTRUMPAPPROVE | 92 | $-22.38 (-2.5%) | $-55.54 (-2.5%) | $-52.90 (-2.4%) | $-123.89 (-2.7%) | $-67.05 (-1.5%) | $-276.87 (-3.1%) | $-71.04 (-0.9%) |
| KXDIESELD | 53 | $-4.97 (-1.0%) | $-8.65 (-0.7%) | $-8.35 (-0.6%) | $-17.83 (-0.7%) | $-18.81 (-0.7%) | $-37.43 (-0.7%) | $-40.81 (-0.8%) |
| KXTSAW | 3 | $-9.79 (-32.9%) | $-23.72 (-32.2%) | $-23.72 (-32.2%) | $-48.13 (-32.5%) | $-48.13 (-32.5%) | $-96.21 (-32.3%) | $-96.24 (-32.3%) |
| KXRAIN (storm filter) | 78 | $+0.45 (+0.1%) | $+2.61 (+0.1%) | $-1.71 (-0.1%) | $+4.98 (+0.1%) | $+5.03 (+0.1%) | $-2.05 (-0.0%) | $+38.80 (+0.6%) |
| KXRT | 4 | $+3.00 (+7.7%) | $+7.68 (+7.8%) | $+7.68 (+7.8%) | $+15.44 (+7.8%) | $+15.44 (+7.8%) | $+30.70 (+7.7%) | $+31.13 (+7.8%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 1 | $+1.13 (+11.4%) | $+2.78 (+11.5%) | $+2.78 (+11.5%) | $+5.67 (+11.5%) | $+5.66 (+11.5%) | $+9.06 (+9.1%) | $+11.43 (+11.5%) |
| KXALBUMEQUIV | 7 | $+3.13 (+4.7%) | $+8.09 (+4.7%) | $+8.20 (+4.8%) | $+16.08 (+4.7%) | $+16.68 (+4.8%) | $+30.85 (+4.8%) | $+33.10 (+4.8%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 448 | $+3.46 (+0.1%) | $+25.91 (+0.2%) | $+35.30 (+0.3%) | $+26.46 (+0.1%) | $+112.32 (+0.5%) | $-90.82 (-0.2%) | $+92.77 (+0.2%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 445 | 398 | $+22.54 | +0.5% |
| 12h before close | 242 | 214 | $-31.51 | -1.3% |
| 6h before close | 162 | 142 | $-72.27 | -4.6% |
| 2h before close | 78 | 69 | $-25.10 | -3.3% |

Only bets logged after Dec 5 with all three checkpoints (445 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 457 | 412 | $+76.50 | +1.7% |
| Price 80-95c only | 194 | 179 | $+59.46 | +3.2% |
| Rain: 'no rain' only | 357 | 321 | $+32.82 | +0.9% |
| One bet per event on clustered markets | 364 | 327 | $+95.02 | +2.7% |
| All three filters | 113 | 102 | $+16.87 | +1.6% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
