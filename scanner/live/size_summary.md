# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-13T13:47+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 311 (41 open, 270 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 7 | $101 | +0.4c / 98% | 98% | +0.4c / 98% | 99% | +0.4c / 92% | 98% |
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 31 | $960 | +0.7c / 98% | 98% | +0.7c / 99% | 99% | +0.7c / 100% | 98% |
| KXRAIN | 134 | $84 | +0.9c / 98% | 97% | +1.1c / 98% | 94% | +1.3c / 98% | 86% |
| KXRAIN (storm filter) | 60 | $126 | +0.7c / 98% | 96% | +0.8c / 99% | 95% | +0.9c / 99% | 91% |
| KXRT | 2 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPACTD | 1 | $74 | +0.7c / 97% | 97% | +0.7c / 99% | 99% | +2.7c / 100% | 100% |
| KXTRUMPAPPROVE | 60 | $63 | +0.6c / 98% | 97% | +0.9c / 98% | 93% | +1.2c / 98% | 85% |
| KXTSAD | 13 | $19 | +0.9c / 98% | 96% | +1.3c / 99% | 91% | +1.6c / 99% | 81% |
| KXTSAW | 2 | $196 | +0.8c / 98% | 98% | +0.8c / 99% | 99% | +0.8c / 100% | 100% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 115 | $+69.50 (+6.2%) | $+180.73 (+6.4%) | $+180.97 (+6.5%) | $+368.35 (+6.5%) | $+357.34 (+6.6%) | $+684.91 (+6.1%) | $+541.17 (+5.5%) |
| KXTSAD | 10 | $-10.80 (-11.2%) | $-26.46 (-10.8%) | $-19.30 (-8.1%) | $-55.65 (-11.3%) | $-30.53 (-6.9%) | $-113.57 (-11.4%) | $-15.41 (-1.9%) |
| KXTRUMPAPPROVE | 54 | $-1.59 (-0.3%) | $-4.58 (-0.3%) | $-4.55 (-0.3%) | $-18.32 (-0.7%) | $+7.32 (+0.3%) | $-65.43 (-1.2%) | $+58.92 (+1.3%) |
| KXDIESELD | 30 | $+12.79 (+4.4%) | $+33.89 (+4.6%) | $+33.88 (+4.6%) | $+67.10 (+4.5%) | $+66.12 (+4.5%) | $+133.50 (+4.5%) | $+130.12 (+4.4%) |
| KXTSAW | 2 | $-9.97 (-49.9%) | $-24.18 (-49.2%) | $-24.18 (-49.2%) | $-49.06 (-49.5%) | $-49.06 (-49.5%) | $-98.09 (-49.3%) | $-98.11 (-49.3%) |
| KXRAIN (storm filter) | 55 | $+12.70 (+2.4%) | $+31.74 (+2.4%) | $+29.17 (+2.2%) | $+65.83 (+2.4%) | $+71.74 (+2.7%) | $+119.78 (+2.2%) | $+152.70 (+3.0%) |
| KXRT | 2 | $+1.50 (+7.7%) | $+3.84 (+7.8%) | $+3.84 (+7.8%) | $+7.72 (+7.8%) | $+7.72 (+7.8%) | $+15.46 (+7.8%) | $+15.46 (+7.8%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 1 | $+1.13 (+11.4%) | $+2.78 (+11.5%) | $+2.78 (+11.5%) | $+5.67 (+11.5%) | $+5.66 (+11.5%) | $+9.06 (+9.1%) | $+11.43 (+11.5%) |
| **All** | 270 | $+75.44 (+2.9%) | $+198.22 (+3.0%) | $+203.07 (+3.1%) | $+392.49 (+2.9%) | $+437.21 (+3.4%) | $+686.94 (+2.6%) | $+797.24 (+3.4%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 270 | 245 | $+75.44 | +2.9% |
| 12h before close | 157 | 142 | $+23.55 | +1.5% |
| 6h before close | 105 | 94 | $-20.12 | -2.0% |
| 2h before close | 54 | 49 | $-0.84 | -0.2% |

Only bets logged after Dec 5 with all three checkpoints (270 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 302 | 278 | $+136.23 | +4.6% |
| Price 80-95c only | 134 | 122 | $+29.40 | +2.3% |
| Rain: 'no rain' only | 239 | 221 | $+108.74 | +4.7% |
| One bet per event on clustered markets | 241 | 221 | $+131.34 | +5.6% |
| All three filters | 81 | 73 | $+13.85 | +1.8% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
