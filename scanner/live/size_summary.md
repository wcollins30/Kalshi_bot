# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-12T16:17+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 280 (37 open, 243 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 5 | $102 | +0.5c / 98% | 98% | +0.5c / 98% | 97% | +0.5c / 89% | 86% |
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 30 | $960 | +0.7c / 98% | 98% | +0.7c / 99% | 99% | +0.7c / 100% | 98% |
| KXRAIN | 116 | $85 | +0.9c / 98% | 97% | +1.1c / 98% | 94% | +1.3c / 98% | 85% |
| KXRAIN (storm filter) | 57 | $126 | +0.7c / 98% | 96% | +0.8c / 99% | 95% | +0.9c / 99% | 92% |
| KXRT | 2 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPACTD | 1 | $74 | +0.7c / 97% | 97% | +0.7c / 99% | 99% | +2.7c / 100% | 100% |
| KXTRUMPAPPROVE | 54 | $62 | +0.6c / 98% | 97% | +0.8c / 98% | 94% | +1.1c / 98% | 86% |
| KXTSAD | 12 | $36 | +0.9c / 98% | 96% | +1.3c / 99% | 90% | +1.6c / 99% | 82% |
| KXTSAW | 2 | $196 | +0.8c / 98% | 98% | +0.8c / 99% | 99% | +0.8c / 100% | 100% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 101 | $+39.54 (+4.0%) | $+105.00 (+4.2%) | $+104.81 (+4.3%) | $+216.37 (+4.4%) | $+204.68 (+4.3%) | $+384.63 (+3.9%) | $+232.08 (+2.8%) |
| KXTSAD | 10 | $-10.80 (-11.2%) | $-26.46 (-10.8%) | $-19.30 (-8.1%) | $-55.65 (-11.3%) | $-30.53 (-6.9%) | $-113.57 (-11.4%) | $-15.41 (-1.9%) |
| KXTRUMPAPPROVE | 48 | $-6.31 (-1.4%) | $-16.90 (-1.4%) | $-16.87 (-1.5%) | $-42.72 (-1.8%) | $-16.92 (-0.8%) | $-113.23 (-2.4%) | $+12.35 (+0.3%) |
| KXDIESELD | 27 | $+9.65 (+3.7%) | $+25.84 (+3.9%) | $+25.83 (+3.9%) | $+50.95 (+3.8%) | $+49.97 (+3.8%) | $+101.11 (+3.8%) | $+97.73 (+3.7%) |
| KXTSAW | 2 | $-9.97 (-49.9%) | $-24.18 (-49.2%) | $-24.18 (-49.2%) | $-49.06 (-49.5%) | $-49.06 (-49.5%) | $-98.09 (-49.3%) | $-98.11 (-49.3%) |
| KXRAIN (storm filter) | 51 | $+8.34 (+1.7%) | $+20.34 (+1.6%) | $+17.77 (+1.5%) | $+42.98 (+1.7%) | $+48.90 (+2.0%) | $+74.56 (+1.5%) | $+108.52 (+2.3%) |
| KXRT | 2 | $+1.50 (+7.7%) | $+3.84 (+7.8%) | $+3.84 (+7.8%) | $+7.72 (+7.8%) | $+7.72 (+7.8%) | $+15.46 (+7.8%) | $+15.46 (+7.8%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 1 | $+1.13 (+11.4%) | $+2.78 (+11.5%) | $+2.78 (+11.5%) | $+5.67 (+11.5%) | $+5.66 (+11.5%) | $+9.06 (+9.1%) | $+11.43 (+11.5%) |
| **All** | 243 | $+33.26 (+1.4%) | $+90.72 (+1.5%) | $+95.14 (+1.6%) | $+177.11 (+1.5%) | $+221.32 (+1.9%) | $+261.25 (+1.1%) | $+365.01 (+1.7%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 243 | 218 | $+33.26 | +1.4% |
| 12h before close | 143 | 128 | $-7.10 | -0.5% |
| 6h before close | 97 | 86 | $-35.39 | -3.8% |
| 2h before close | 47 | 42 | $-14.94 | -3.3% |

Only bets logged after Dec 5 with all three checkpoints (243 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 279 | 255 | $+98.41 | +3.6% |
| Price 80-95c only | 127 | 115 | $+21.30 | +1.7% |
| Rain: 'no rain' only | 224 | 206 | $+91.12 | +4.2% |
| One bet per event on clustered markets | 223 | 203 | $+98.06 | +4.5% |
| All three filters | 77 | 69 | $+8.97 | +1.2% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
