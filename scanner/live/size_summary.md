# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-07T14:17+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 81 (44 open, 37 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 4 | $970 | +0.6c / 98% | 98% | +0.7c / 99% | 96% | +0.9c / 100% | 85% |
| KXRAIN | 38 | $109 | +0.7c / 98% | 98% | +0.9c / 99% | 97% | +1.0c / 98% | 89% |
| KXRAIN (storm filter) | 15 | $109 | +0.6c / 98% | 95% | +0.7c / 99% | 92% | +0.9c / 99% | 89% |
| KXRT | 2 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPAPPROVE | 15 | $32 | +0.5c / 98% | 96% | +0.7c / 99% | 94% | +0.9c / 100% | 87% |
| KXTSAD | 4 | $19 | +0.5c / 97% | 97% | +0.8c / 99% | 99% | +1.0c / 100% | 90% |
| KXTSAW | 2 | $196 | +0.8c / 98% | 98% | +0.8c / 99% | 99% | +0.8c / 100% | 100% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 21 | $+18.06 (+8.9%) | $+44.96 (+8.7%) | $+46.45 (+9.0%) | $+85.96 (+8.3%) | $+94.74 (+9.4%) | $+153.82 (+7.5%) | $+134.38 (+7.5%) |
| KXTRUMPAPPROVE | 8 | $+3.09 (+4.0%) | $+7.73 (+3.9%) | $+7.64 (+4.0%) | $+14.19 (+3.6%) | $+14.44 (+4.0%) | $+27.18 (+3.4%) | $+26.26 (+4.3%) |
| KXDIESELD | 1 | $+1.55 (+16.4%) | $+4.09 (+16.4%) | $+4.08 (+16.4%) | $+8.10 (+16.2%) | $+7.04 (+16.4%) | $+15.07 (+15.1%) | $+7.04 (+16.4%) |
| KXTSAW | 2 | $-9.97 (-49.9%) | $-24.18 (-49.2%) | $-24.18 (-49.2%) | $-49.06 (-49.5%) | $-49.06 (-49.5%) | $-98.09 (-49.3%) | $-98.11 (-49.3%) |
| KXRAIN (storm filter) | 5 | $+4.66 (+9.6%) | $+11.97 (+9.8%) | $+11.97 (+9.8%) | $+24.35 (+9.9%) | $+24.34 (+9.9%) | $+47.99 (+9.7%) | $+48.90 (+9.8%) |
| **All** | 37 | $+17.39 (+4.8%) | $+44.57 (+4.9%) | $+45.96 (+5.1%) | $+83.54 (+4.6%) | $+91.50 (+5.2%) | $+145.97 (+4.0%) | $+118.47 (+3.8%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 37 | 35 | $+17.39 | +4.8% |
| 12h before close | 17 | 16 | $+5.14 | +3.1% |
| 6h before close | 11 | 10 | $-0.71 | -0.7% |
| 2h before close | 3 | 2 | $-9.20 | -31.5% |

Only bets logged after Dec 5 with all three checkpoints (37 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 117 | 111 | $+81.91 | +7.2% |
| Price 80-95c only | 48 | 47 | $+44.05 | +9.6% |
| Rain: 'no rain' only | 79 | 76 | $+70.27 | +9.1% |
| One bet per event on clustered markets | 96 | 90 | $+71.26 | +7.6% |
| All three filters | 23 | 22 | $+17.18 | +7.8% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
