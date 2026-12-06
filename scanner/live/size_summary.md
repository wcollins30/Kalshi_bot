# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-06T05:32+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 26 (26 open, 0 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXDIESELD | 1 | $42 | +0.9c / 100% | 100% | +1.0c / 100% | 86% | +1.9c / 100% | 43% |
| KXRAIN | 12 | $64 | +0.8c / 99% | 98% | +1.0c / 99% | 93% | +1.2c / 100% | 83% |
| KXRAIN (storm filter) | 5 | $432 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.7c / 99% | 95% |
| KXTRUMPAPPROVE | 6 | $20 | +0.3c / 98% | 98% | +0.7c / 99% | 98% | +0.9c / 100% | 82% |
| KXTSAD | 1 | $19 | +0.5c / 97% | 97% | +0.9c / 99% | 99% | +1.0c / 100% | 100% |
| KXTSAW | 1 | $196 | +0.2c / 98% | 98% | +0.1c / 98% | 98% | +0.1c / 99% | 99% |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 0 | 0 | $+0.00 | +0.0% |
| 12h before close | 0 | 0 | $+0.00 | +0.0% |
| 6h before close | 0 | 0 | $+0.00 | +0.0% |
| 2h before close | 0 | 0 | $+0.00 | +0.0% |

Only bets logged after Dec 5 with all three checkpoints (0 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 59 | 56 | $+28.52 | +5.0% |
| Price 80-95c only | 27 | 27 | $+28.58 | +11.1% |
| Rain: 'no rain' only | 45 | 44 | $+38.54 | +8.8% |
| One bet per event on clustered markets | 45 | 42 | $+20.78 | +4.8% |
| All three filters | 15 | 15 | $+16.81 | +11.7% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
