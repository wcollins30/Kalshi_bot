# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-06T17:02+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 46 (42 open, 4 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXDIESELD | 4 | $970 | +0.6c / 98% | 98% | +0.7c / 99% | 96% | +0.9c / 100% | 85% |
| KXRAIN | 22 | $64 | +0.8c / 98% | 98% | +1.1c / 99% | 96% | +1.3c / 98% | 86% |
| KXRAIN (storm filter) | 6 | $432 | +0.6c / 98% | 98% | +0.7c / 99% | 99% | +0.9c / 99% | 99% |
| KXRT | 2 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPAPPROVE | 8 | $20 | +0.4c / 99% | 95% | +0.8c / 99% | 90% | +0.9c / 100% | 76% |
| KXTSAD | 3 | $19 | +0.6c / 97% | 97% | +0.8c / 99% | 99% | +1.0c / 100% | 100% |
| KXTSAW | 1 | $196 | +0.2c / 98% | 98% | +0.1c / 98% | 98% | +0.1c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 3 | $+7.10 (+23.7%) | $+16.85 (+22.7%) | $+17.48 (+23.8%) | $+32.79 (+22.1%) | $+35.17 (+23.6%) | $+63.88 (+21.4%) | $+55.99 (+21.7%) |
| KXDIESELD | 1 | $+1.55 (+16.4%) | $+4.09 (+16.4%) | $+4.08 (+16.4%) | $+8.10 (+16.2%) | $+7.04 (+16.4%) | $+15.07 (+15.1%) | $+7.04 (+16.4%) |
| **All** | 4 | $+8.65 (+22.0%) | $+20.94 (+21.1%) | $+21.56 (+21.9%) | $+40.89 (+20.6%) | $+42.21 (+22.0%) | $+78.95 (+19.8%) | $+63.03 (+20.9%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 4 | 4 | $+8.65 | +22.0% |
| 12h before close | 3 | 3 | $+5.65 | +19.3% |
| 6h before close | 3 | 3 | $+3.28 | +11.4% |
| 2h before close | 0 | 0 | $+0.00 | +0.0% |

Only bets logged after Dec 5 with all three checkpoints (4 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 89 | 85 | $+77.83 | +9.0% |
| Price 80-95c only | 37 | 37 | $+41.30 | +11.7% |
| Rain: 'no rain' only | 62 | 61 | $+79.86 | +13.2% |
| One bet per event on clustered markets | 75 | 71 | $+70.09 | +9.6% |
| All three filters | 20 | 20 | $+23.11 | +12.0% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
