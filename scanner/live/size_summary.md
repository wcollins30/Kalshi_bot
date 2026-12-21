# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-21T15:32+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 595 (42 open, 553 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 14 | $99 | +0.4c / 98% | 98% | +0.4c / 95% | 96% | +0.4c / 90% | 94% |
| KXBBSINGLE | 5 | $16 | +0.8c / 98% | 97% | +1.2c / 98% | 87% | +1.4c / 89% | 47% |
| KXDIESELD | 71 | $950 | +0.7c / 98% | 98% | +0.7c / 99% | 98% | +0.7c / 99% | 98% |
| KXRAIN | 247 | $95 | +0.9c / 98% | 97% | +1.0c / 99% | 96% | +1.2c / 98% | 88% |
| KXRAIN (storm filter) | 108 | $157 | +0.7c / 98% | 96% | +0.7c / 99% | 95% | +0.8c / 99% | 91% |
| KXRT | 9 | $738 | +0.6c / 98% | 99% | +0.6c / 99% | 99% | +0.7c / 99% | 99% |
| KXTRUMPACTD | 2 | $74 | +1.0c / 98% | 98% | +1.0c / 99% | 99% | +3.0c / 92% | 100% |
| KXTRUMPAPPROVE | 106 | $60 | +0.5c / 98% | 97% | +0.8c / 99% | 95% | +1.2c / 98% | 88% |
| KXTSAD | 25 | $37 | +1.1c / 98% | 97% | +1.5c / 99% | 91% | +2.0c / 99% | 80% |
| KXTSAW | 5 | $143 | +0.7c / 98% | 98% | +0.7c / 99% | 99% | +0.8c / 100% | 100% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 228 | $+84.22 (+3.8%) | $+220.92 (+3.9%) | $+223.05 (+4.0%) | $+439.13 (+3.9%) | $+442.35 (+4.1%) | $+787.22 (+3.5%) | $+652.59 (+3.3%) |
| KXTSAD | 25 | $-6.76 (-2.8%) | $-17.59 (-2.9%) | $-8.27 (-1.4%) | $-41.47 (-3.3%) | $-14.58 (-1.3%) | $-104.56 (-4.2%) | $-15.12 (-0.8%) |
| KXTRUMPAPPROVE | 100 | $-17.74 (-1.8%) | $-44.10 (-1.8%) | $-41.23 (-1.7%) | $-101.95 (-2.1%) | $-43.76 (-0.9%) | $-238.33 (-2.4%) | $-26.86 (-0.3%) |
| KXDIESELD | 65 | $+6.58 (+1.0%) | $+21.14 (+1.3%) | $+21.44 (+1.3%) | $+42.05 (+1.3%) | $+33.64 (+1.1%) | $+81.52 (+1.3%) | $+55.27 (+0.9%) |
| KXTSAW | 5 | $-6.70 (-13.8%) | $-15.68 (-12.8%) | $-15.68 (-12.8%) | $-31.91 (-12.9%) | $-31.92 (-12.9%) | $-63.96 (-12.8%) | $-63.51 (-12.8%) |
| KXRAIN (storm filter) | 103 | $+22.16 (+2.2%) | $+57.88 (+2.3%) | $+52.85 (+2.1%) | $+115.36 (+2.3%) | $+108.13 (+2.2%) | $+215.55 (+2.1%) | $+227.49 (+2.4%) |
| KXRT | 9 | $-4.97 (-5.7%) | $-11.37 (-5.1%) | $-11.71 (-5.3%) | $-23.46 (-5.3%) | $-22.83 (-5.1%) | $-47.79 (-5.3%) | $-44.98 (-5.0%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 2 | $+4.33 (+22.0%) | $+10.91 (+22.2%) | $+10.91 (+22.2%) | $+21.94 (+22.1%) | $+21.92 (+22.1%) | $+33.85 (+18.4%) | $+43.95 (+22.1%) |
| KXALBUMEQUIV | 12 | $+4.21 (+3.6%) | $+10.72 (+3.6%) | $+10.95 (+3.7%) | $+20.93 (+3.7%) | $+21.72 (+3.8%) | $+39.88 (+3.7%) | $+42.76 (+3.8%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 553 | $+66.43 (+1.2%) | $+185.61 (+1.4%) | $+195.09 (+1.5%) | $+344.20 (+1.3%) | $+418.30 (+1.6%) | $+507.74 (+0.9%) | $+676.09 (+1.4%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 550 | 499 | $+85.51 | +1.6% |
| 12h before close | 294 | 264 | $+2.40 | +0.1% |
| 6h before close | 200 | 178 | $-60.93 | -3.1% |
| 2h before close | 101 | 90 | $-34.79 | -3.6% |

Only bets logged after Dec 5 with all three checkpoints (550 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 537 | 488 | $+117.76 | +2.3% |
| Price 80-95c only | 233 | 216 | $+78.66 | +3.5% |
| Rain: 'no rain' only | 429 | 390 | $+76.18 | +1.8% |
| One bet per event on clustered markets | 438 | 397 | $+132.09 | +3.1% |
| All three filters | 144 | 131 | $+27.72 | +2.0% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
