# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-06T13:17+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 39 (36 open, 3 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXDIESELD | 1 | $42 | +0.9c / 100% | 100% | +1.0c / 100% | 86% | +1.9c / 100% | 43% |
| KXRAIN | 22 | $64 | +0.8c / 98% | 98% | +1.1c / 99% | 96% | +1.3c / 98% | 86% |
| KXRAIN (storm filter) | 5 | $432 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.7c / 99% | 99% |
| KXTRUMPAPPROVE | 8 | $20 | +0.4c / 99% | 95% | +0.8c / 99% | 90% | +0.9c / 100% | 76% |
| KXTSAD | 2 | $19 | +0.7c / 97% | 97% | +1.0c / 99% | 99% | +1.4c / 100% | 100% |
| KXTSAW | 1 | $196 | +0.2c / 98% | 98% | +0.1c / 98% | 98% | +0.1c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 3 | $+7.10 (+23.7%) | $+16.85 (+22.7%) | $+17.48 (+23.8%) | $+32.79 (+22.1%) | $+35.17 (+23.6%) | $+63.88 (+21.4%) | $+55.99 (+21.7%) |
| **All** | 3 | $+7.10 (+23.7%) | $+16.85 (+22.7%) | $+17.48 (+23.8%) | $+32.79 (+22.1%) | $+35.17 (+23.6%) | $+63.88 (+21.4%) | $+55.99 (+21.7%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 3 | 3 | $+7.10 | +23.7% |
| 12h before close | 2 | 2 | $+4.10 | +20.6% |
| 6h before close | 2 | 2 | $+1.73 | +9.0% |
| 2h before close | 0 | 0 | $+0.00 | +0.0% |

Only bets logged after Dec 5 with all three checkpoints (3 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 85 | 81 | $+74.02 | +9.0% |
| Price 80-95c only | 34 | 34 | $+37.76 | +11.6% |
| Rain: 'no rain' only | 60 | 59 | $+78.04 | +13.4% |
| One bet per event on clustered markets | 71 | 67 | $+66.28 | +9.6% |
| All three filters | 19 | 19 | $+21.56 | +11.8% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
