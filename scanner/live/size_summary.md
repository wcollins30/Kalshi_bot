# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-07T14:47+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 83 (39 open, 44 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 4 | $970 | +0.6c / 98% | 98% | +0.7c / 99% | 96% | +0.9c / 100% | 85% |
| KXRAIN | 38 | $109 | +0.7c / 98% | 98% | +0.9c / 99% | 97% | +1.0c / 98% | 89% |
| KXRAIN (storm filter) | 15 | $109 | +0.6c / 98% | 95% | +0.7c / 99% | 92% | +0.9c / 99% | 89% |
| KXRT | 2 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPAPPROVE | 16 | $36 | +0.5c / 98% | 96% | +0.7c / 99% | 93% | +1.0c / 100% | 84% |
| KXTSAD | 5 | $19 | +1.0c / 97% | 90% | +1.4c / 99% | 86% | +1.7c / 100% | 75% |
| KXTSAW | 2 | $196 | +0.8c / 98% | 98% | +0.8c / 99% | 99% | +0.8c / 100% | 100% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 21 | $+18.06 (+8.9%) | $+44.96 (+8.7%) | $+46.45 (+9.0%) | $+85.96 (+8.3%) | $+94.74 (+9.4%) | $+153.82 (+7.5%) | $+134.38 (+7.5%) |
| KXTSAD | 4 | $-8.06 (-20.6%) | $-20.34 (-20.9%) | $-20.26 (-20.8%) | $-42.12 (-21.3%) | $-41.48 (-20.9%) | $-84.99 (-21.3%) | $-44.17 (-12.3%) |
| KXTRUMPAPPROVE | 8 | $+3.09 (+4.0%) | $+7.73 (+3.9%) | $+7.64 (+4.0%) | $+14.19 (+3.6%) | $+14.44 (+4.0%) | $+27.18 (+3.4%) | $+26.26 (+4.3%) |
| KXDIESELD | 4 | $+4.20 (+10.8%) | $+10.63 (+10.8%) | $+10.62 (+10.8%) | $+21.38 (+10.8%) | $+20.32 (+10.6%) | $+41.82 (+10.5%) | $+33.79 (+9.9%) |
| KXTSAW | 2 | $-9.97 (-49.9%) | $-24.18 (-49.2%) | $-24.18 (-49.2%) | $-49.06 (-49.5%) | $-49.06 (-49.5%) | $-98.09 (-49.3%) | $-98.11 (-49.3%) |
| KXRAIN (storm filter) | 5 | $+4.66 (+9.6%) | $+11.97 (+9.8%) | $+11.97 (+9.8%) | $+24.35 (+9.9%) | $+24.34 (+9.9%) | $+47.99 (+9.7%) | $+48.90 (+9.8%) |
| **All** | 44 | $+11.98 (+2.8%) | $+30.77 (+2.8%) | $+32.24 (+3.0%) | $+54.70 (+2.5%) | $+63.30 (+3.0%) | $+87.73 (+2.0%) | $+101.05 (+2.7%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 44 | 41 | $+11.98 | +2.8% |
| 12h before close | 22 | 20 | $-1.58 | -0.7% |
| 6h before close | 14 | 12 | $-8.95 | -6.6% |
| 2h before close | 6 | 4 | $-16.87 | -29.2% |

Only bets logged after Dec 5 with all three checkpoints (44 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 126 | 119 | $+80.81 | +6.6% |
| Price 80-95c only | 52 | 51 | $+47.92 | +9.6% |
| Rain: 'no rain' only | 88 | 84 | $+69.17 | +8.1% |
| One bet per event on clustered markets | 105 | 98 | $+70.16 | +6.9% |
| All three filters | 27 | 26 | $+21.05 | +8.1% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
