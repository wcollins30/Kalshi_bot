# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-07T09:47+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 81 (69 open, 12 settled).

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
| KXRAIN | 3 | $+7.10 (+23.7%) | $+16.85 (+22.7%) | $+17.48 (+23.8%) | $+32.79 (+22.1%) | $+35.17 (+23.6%) | $+63.88 (+21.4%) | $+55.99 (+21.7%) |
| KXTRUMPAPPROVE | 8 | $+3.09 (+4.0%) | $+7.73 (+3.9%) | $+7.64 (+4.0%) | $+14.19 (+3.6%) | $+14.44 (+4.0%) | $+27.18 (+3.4%) | $+26.26 (+4.3%) |
| KXDIESELD | 1 | $+1.55 (+16.4%) | $+4.09 (+16.4%) | $+4.08 (+16.4%) | $+8.10 (+16.2%) | $+7.04 (+16.4%) | $+15.07 (+15.1%) | $+7.04 (+16.4%) |
| **All** | 12 | $+11.74 (+10.0%) | $+28.67 (+9.7%) | $+29.20 (+10.1%) | $+55.08 (+9.3%) | $+56.65 (+10.2%) | $+106.13 (+8.9%) | $+89.29 (+9.8%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 12 | 12 | $+11.74 | +10.0% |
| 12h before close | 5 | 5 | $+7.66 | +15.8% |
| 6h before close | 5 | 5 | $+5.66 | +11.7% |
| 2h before close | 0 | 0 | $+0.00 | +0.0% |

Only bets logged after Dec 5 with all three checkpoints (12 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 97 | 93 | $+80.92 | +8.6% |
| Price 80-95c only | 39 | 39 | $+43.31 | +11.6% |
| Rain: 'no rain' only | 70 | 69 | $+82.95 | +12.2% |
| One bet per event on clustered markets | 76 | 72 | $+70.27 | +9.5% |
| All three filters | 20 | 20 | $+23.11 | +12.0% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
