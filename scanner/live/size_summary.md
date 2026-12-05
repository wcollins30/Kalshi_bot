# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-05T18:17+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 4 (4 open, 0 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 3 | $20 | +1.6c / 99% | 98% | +2.0c / 99% | 99% | +2.4c / 100% | 86% |
| KXTSAD | 1 | $19 | +0.5c / 97% | 97% | +0.9c / 99% | 99% | +1.0c / 100% | 100% |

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
| Current rule (ex Truth Social) | 55 | 52 | $+23.62 | +4.4% |
| Price 80-95c only | 24 | 24 | $+23.86 | +10.5% |
| Rain: 'no rain' only | 41 | 40 | $+33.64 | +8.5% |
| One bet per event on clustered markets | 41 | 38 | $+15.88 | +4.0% |
| All three filters | 12 | 12 | $+12.09 | +10.6% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
