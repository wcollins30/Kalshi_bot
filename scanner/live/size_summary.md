# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-30T13:47+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 913 (37 open, 876 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 14 | $99 | +0.4c / 98% | 98% | +0.4c / 95% | 96% | +0.4c / 90% | 94% |
| KXBBSINGLE | 5 | $16 | +0.8c / 98% | 97% | +1.2c / 98% | 87% | +1.4c / 89% | 47% |
| KXDIESELD | 138 | $950 | +0.7c / 98% | 98% | +0.7c / 99% | 99% | +0.7c / 99% | 98% |
| KXRAIN | 376 | $88 | +0.9c / 98% | 97% | +1.0c / 99% | 95% | +1.3c / 99% | 87% |
| KXRAIN (storm filter) | 153 | $157 | +0.7c / 98% | 96% | +0.7c / 99% | 94% | +0.9c / 99% | 90% |
| KXRT | 16 | $403 | +0.8c / 98% | 98% | +0.9c / 99% | 97% | +0.9c / 99% | 92% |
| KXTRUMPACTD | 6 | $74 | +1.5c / 98% | 99% | +2.3c / 99% | 99% | +3.5c / 95% | 87% |
| KXTRUMPAPPROVE | 161 | $50 | +0.6c / 98% | 98% | +0.8c / 98% | 95% | +1.3c / 95% | 87% |
| KXTSAD | 33 | $37 | +1.1c / 98% | 97% | +1.4c / 98% | 91% | +1.9c / 97% | 81% |
| KXTSAW | 8 | $143 | +0.6c / 98% | 98% | +0.6c / 99% | 99% | +0.9c / 99% | 93% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 361 | $+58.13 (+1.7%) | $+156.14 (+1.8%) | $+145.55 (+1.7%) | $+294.76 (+1.7%) | $+277.25 (+1.6%) | $+435.96 (+1.2%) | $+397.01 (+1.3%) |
| KXTSAD | 33 | $+3.70 (+1.2%) | $+8.70 (+1.1%) | $+18.16 (+2.3%) | $+7.81 (+0.5%) | $+32.05 (+2.1%) | $-15.39 (-0.5%) | $+69.54 (+2.6%) |
| KXTRUMPAPPROVE | 152 | $-11.87 (-0.8%) | $-34.93 (-0.9%) | $-30.21 (-0.8%) | $-93.78 (-1.3%) | $-28.01 (-0.4%) | $-265.72 (-1.8%) | $-20.01 (-0.2%) |
| KXDIESELD | 128 | $-87.38 (-7.1%) | $-217.51 (-6.9%) | $-217.21 (-6.9%) | $-437.11 (-6.9%) | $-445.62 (-7.1%) | $-881.24 (-6.9%) | $-859.72 (-6.8%) |
| KXTSAW | 8 | $-5.12 (-6.6%) | $-11.77 (-6.0%) | $-11.77 (-6.0%) | $-23.93 (-6.1%) | $-23.95 (-6.1%) | $-50.94 (-6.4%) | $-52.56 (-7.0%) |
| KXRAIN (storm filter) | 151 | $+29.23 (+2.0%) | $+78.14 (+2.1%) | $+70.49 (+1.9%) | $+154.45 (+2.1%) | $+154.89 (+2.2%) | $+280.59 (+1.9%) | $+303.49 (+2.2%) |
| KXRT | 16 | $-5.80 (-3.7%) | $-13.71 (-3.5%) | $-13.20 (-3.4%) | $-27.51 (-3.5%) | $-17.94 (-2.3%) | $-55.33 (-3.5%) | $+1.00 (+0.1%) |
| KXBBSINGLE | 5 | $+3.03 (+6.2%) | $+6.91 (+5.7%) | $+7.75 (+6.4%) | $+12.83 (+5.2%) | $+14.89 (+6.8%) | $+24.02 (+5.4%) | $+15.31 (+6.5%) |
| KXTRUMPACTD | 5 | $-4.40 (-9.1%) | $-11.00 (-8.9%) | $-11.38 (-9.2%) | $-22.24 (-9.0%) | $-22.65 (-9.1%) | $-56.12 (-11.6%) | $-11.65 (-2.8%) |
| KXALBUMEQUIV | 14 | $+5.13 (+3.8%) | $+13.11 (+3.8%) | $+13.34 (+3.9%) | $+25.66 (+3.8%) | $+26.65 (+4.0%) | $+49.03 (+3.9%) | $+52.57 (+4.0%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 876 | $-34.43 (-0.4%) | $-73.60 (-0.3%) | $-76.16 (-0.4%) | $-206.33 (-0.5%) | $-129.71 (-0.3%) | $-732.10 (-0.9%) | $-301.48 (-0.4%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 873 | 775 | $-15.35 | -0.2% |
| 12h before close | 454 | 407 | $+14.82 | +0.3% |
| 6h before close | 311 | 281 | $-69.04 | -2.3% |
| 2h before close | 159 | 143 | $-46.15 | -3.0% |

Only bets logged after Dec 5 with all three checkpoints (873 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 812 | 721 | $+9.83 | +0.1% |
| Price 80-95c only | 347 | 316 | $+68.97 | +2.1% |
| Rain: 'no rain' only | 650 | 578 | $-22.40 | -0.4% |
| One bet per event on clustered markets | 670 | 590 | $+20.66 | +0.3% |
| All three filters | 221 | 197 | $+5.75 | +0.3% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
