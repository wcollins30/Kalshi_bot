# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-30T15:32+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 916 (31 open, 885 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 14 | $99 | +0.4c / 98% | 98% | +0.4c / 95% | 96% | +0.4c / 90% | 94% |
| KXBBSINGLE | 5 | $16 | +0.8c / 98% | 97% | +1.2c / 98% | 87% | +1.4c / 89% | 47% |
| KXDIESELD | 139 | $950 | +0.7c / 98% | 98% | +0.7c / 99% | 98% | +0.7c / 99% | 98% |
| KXRAIN | 377 | $88 | +0.9c / 98% | 97% | +1.0c / 99% | 95% | +1.3c / 99% | 87% |
| KXRAIN (storm filter) | 154 | $168 | +0.7c / 98% | 96% | +0.7c / 99% | 94% | +0.9c / 99% | 90% |
| KXRT | 16 | $403 | +0.8c / 98% | 98% | +0.9c / 99% | 97% | +0.9c / 99% | 92% |
| KXTRUMPACTD | 6 | $74 | +1.5c / 98% | 99% | +2.3c / 99% | 99% | +3.5c / 95% | 87% |
| KXTRUMPAPPROVE | 161 | $50 | +0.6c / 98% | 98% | +0.8c / 98% | 95% | +1.3c / 95% | 87% |
| KXTSAD | 33 | $37 | +1.1c / 98% | 97% | +1.4c / 98% | 91% | +1.9c / 97% | 81% |
| KXTSAW | 8 | $143 | +0.6c / 98% | 98% | +0.6c / 99% | 99% | +0.9c / 99% | 93% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 363 | $+60.14 (+1.7%) | $+161.15 (+1.8%) | $+150.78 (+1.7%) | $+304.79 (+1.7%) | $+287.37 (+1.7%) | $+456.06 (+1.3%) | $+418.24 (+1.3%) |
| KXTSAD | 33 | $+3.70 (+1.2%) | $+8.70 (+1.1%) | $+18.16 (+2.3%) | $+7.81 (+0.5%) | $+32.05 (+2.1%) | $-15.39 (-0.5%) | $+69.54 (+2.6%) |
| KXTRUMPAPPROVE | 152 | $-11.87 (-0.8%) | $-34.93 (-0.9%) | $-30.21 (-0.8%) | $-93.78 (-1.3%) | $-28.01 (-0.4%) | $-265.72 (-1.8%) | $-20.01 (-0.2%) |
| KXDIESELD | 134 | $-77.59 (-6.0%) | $-193.20 (-5.9%) | $-192.90 (-5.9%) | $-388.08 (-5.9%) | $-396.59 (-6.0%) | $-782.68 (-5.9%) | $-761.16 (-5.8%) |
| KXTSAW | 8 | $-5.12 (-6.6%) | $-11.77 (-6.0%) | $-11.77 (-6.0%) | $-23.93 (-6.1%) | $-23.95 (-6.1%) | $-50.94 (-6.4%) | $-52.56 (-7.0%) |
| KXRAIN (storm filter) | 151 | $+29.23 (+2.0%) | $+78.14 (+2.1%) | $+70.49 (+1.9%) | $+154.45 (+2.1%) | $+154.89 (+2.2%) | $+280.59 (+1.9%) | $+303.49 (+2.2%) |
| KXRT | 16 | $-5.80 (-3.7%) | $-13.71 (-3.5%) | $-13.20 (-3.4%) | $-27.51 (-3.5%) | $-17.94 (-2.3%) | $-55.33 (-3.5%) | $+1.00 (+0.1%) |
| KXBBSINGLE | 5 | $+3.03 (+6.2%) | $+6.91 (+5.7%) | $+7.75 (+6.4%) | $+12.83 (+5.2%) | $+14.89 (+6.8%) | $+24.02 (+5.4%) | $+15.31 (+6.5%) |
| KXTRUMPACTD | 6 | $-2.75 (-4.8%) | $-6.64 (-4.5%) | $-7.02 (-4.7%) | $-13.51 (-4.5%) | $-13.93 (-4.7%) | $-41.07 (-7.2%) | $+5.95 (+1.1%) |
| KXALBUMEQUIV | 14 | $+5.13 (+3.8%) | $+13.11 (+3.8%) | $+13.34 (+3.9%) | $+25.66 (+3.8%) | $+26.65 (+4.0%) | $+49.03 (+3.9%) | $+52.57 (+4.0%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 885 | $-20.98 (-0.2%) | $-39.92 (-0.2%) | $-42.26 (-0.2%) | $-138.54 (-0.3%) | $-61.84 (-0.1%) | $-598.39 (-0.7%) | $-164.09 (-0.2%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 882 | 784 | $-1.90 | -0.0% |
| 12h before close | 458 | 411 | $+20.34 | +0.5% |
| 6h before close | 313 | 283 | $-67.35 | -2.2% |
| 2h before close | 161 | 145 | $-45.70 | -2.9% |

Only bets logged after Dec 5 with all three checkpoints (882 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 821 | 730 | $+23.28 | +0.3% |
| Price 80-95c only | 354 | 323 | $+79.17 | +2.3% |
| Rain: 'no rain' only | 657 | 585 | $-10.96 | -0.2% |
| One bet per event on clustered markets | 679 | 599 | $+34.11 | +0.5% |
| All three filters | 226 | 202 | $+13.94 | +0.6% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
