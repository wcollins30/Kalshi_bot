# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-05T14:47+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 1 (1 open, 0 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 1 | $40 | +1.5c / 99% | 99% | +1.6c / 99% | 81% | +2.4c / 100% | 41% |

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
| Current rule (ex Truth Social) | 45 | 42 | $+17.06 | +3.9% |
| Price 80-95c only | 23 | 23 | $+21.94 | +10.1% |
| Rain: 'no rain' only | 32 | 31 | $+27.26 | +8.8% |
| One bet per event on clustered markets | 37 | 34 | $+10.40 | +2.9% |
| All three filters | 11 | 11 | $+10.17 | +9.8% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
