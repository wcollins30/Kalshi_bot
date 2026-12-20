# Bet size test: what if the paper bets were bigger? (PAPER, data only)

Updated 2026-12-20T14:47+00:00. Each paper bet is re-priced at $25/$50/$100 from the live order book.
- **One-shot**: buy it all at once, walking up the book. **Split**: take at most half the best-price depth per 15-min check, only within 1c of the signal price, for up to ~2 hours.
- Bets logged: 549 (54 open, 495 settled).

## Fills (all logged bets)

| Market | Bets | Median $ at best price | $25 one-shot slip / filled | $25 split filled | $50 one-shot slip / filled | $50 split filled | $100 one-shot slip / filled | $100 split filled |
|---|---|---|---|---|---|---|---|---|
| KXALBUMEQUIV | 14 | $99 | +0.4c / 98% | 98% | +0.4c / 95% | 96% | +0.4c / 90% | 94% |
| KXBBSINGLE | 1 | $42 | +0.2c / 98% | 98% | +0.3c / 98% | 98% | +0.7c / 100% | 53% |
| KXDIESELD | 64 | $950 | +0.7c / 98% | 98% | +0.7c / 99% | 98% | +0.7c / 99% | 97% |
| KXRAIN | 231 | $96 | +0.9c / 98% | 97% | +1.0c / 99% | 95% | +1.2c / 98% | 88% |
| KXRAIN (storm filter) | 103 | $168 | +0.7c / 98% | 96% | +0.7c / 99% | 94% | +0.8c / 99% | 91% |
| KXRT | 4 | $2,561 | +0.5c / 98% | 98% | +0.5c / 99% | 99% | +0.5c / 99% | 99% |
| KXTRUMPACTD | 2 | $74 | +1.0c / 98% | 98% | +1.0c / 99% | 99% | +3.0c / 92% | 100% |
| KXTRUMPAPPROVE | 100 | $60 | +0.6c / 98% | 97% | +0.8c / 99% | 95% | +1.2c / 98% | 87% |
| KXTSAD | 22 | $37 | +1.1c / 98% | 97% | +1.5c / 99% | 91% | +2.0c / 99% | 80% |
| KXTSAW | 5 | $143 | +0.7c / 98% | 98% | +0.7c / 99% | 99% | +0.8c / 100% | 100% |
| KXYTVIEWSW | 3 | $98 | +0.2c / 97% | 97% | +0.2c / 98% | 98% | +0.4c / 99% | 99% |

## Settled results (return on money actually spent)

| Market | Bets | $10 at signal price | $25 one-shot | $25 split | $50 one-shot | $50 split | $100 one-shot | $100 split |
|---|---|---|---|---|---|---|---|---|
| KXRAIN | 209 | $+83.89 (+4.1%) | $+220.76 (+4.3%) | $+222.15 (+4.4%) | $+439.45 (+4.3%) | $+441.11 (+4.4%) | $+790.71 (+3.9%) | $+636.28 (+3.5%) |
| KXTSAD | 19 | $-20.77 (-11.3%) | $-52.24 (-11.2%) | $-42.97 (-9.3%) | $-111.34 (-11.8%) | $-83.61 (-9.8%) | $-231.24 (-12.3%) | $-140.32 (-9.4%) |
| KXTRUMPAPPROVE | 94 | $-20.19 (-2.2%) | $-50.21 (-2.2%) | $-47.57 (-2.1%) | $-113.49 (-2.5%) | $-56.43 (-1.3%) | $-258.84 (-2.8%) | $-50.21 (-0.6%) |
| KXDIESELD | 62 | $+4.63 (+0.8%) | $+15.92 (+1.0%) | $+16.22 (+1.1%) | $+31.56 (+1.0%) | $+23.15 (+0.8%) | $+60.42 (+1.0%) | $+34.17 (+0.6%) |
| KXTSAW | 3 | $-9.79 (-32.9%) | $-23.72 (-32.2%) | $-23.72 (-32.2%) | $-48.13 (-32.5%) | $-48.13 (-32.5%) | $-96.21 (-32.3%) | $-96.24 (-32.3%) |
| KXRAIN (storm filter) | 91 | $+9.45 (+1.1%) | $+25.00 (+1.1%) | $+22.56 (+1.0%) | $+49.91 (+1.1%) | $+54.86 (+1.3%) | $+86.22 (+1.0%) | $+129.46 (+1.6%) |
| KXRT | 4 | $+3.00 (+7.7%) | $+7.68 (+7.8%) | $+7.68 (+7.8%) | $+15.44 (+7.8%) | $+15.44 (+7.8%) | $+30.70 (+7.7%) | $+31.13 (+7.8%) |
| KXBBSINGLE | 1 | $+0.18 (+1.8%) | $+0.46 (+1.9%) | $+0.46 (+1.9%) | $+0.85 (+1.7%) | $+0.90 (+1.8%) | $+1.32 (+1.3%) | $+0.96 (+1.8%) |
| KXTRUMPACTD | 2 | $+4.33 (+22.0%) | $+10.91 (+22.2%) | $+10.91 (+22.2%) | $+21.94 (+22.1%) | $+21.92 (+22.1%) | $+33.85 (+18.4%) | $+43.95 (+22.1%) |
| KXALBUMEQUIV | 7 | $+3.13 (+4.7%) | $+8.09 (+4.7%) | $+8.20 (+4.8%) | $+16.08 (+4.7%) | $+16.68 (+4.8%) | $+30.85 (+4.8%) | $+33.10 (+4.8%) |
| KXYTVIEWSW | 3 | $-19.08 (-65.6%) | $-47.68 (-65.6%) | $-47.68 (-65.6%) | $-97.27 (-66.0%) | $-97.27 (-66.0%) | $-196.96 (-66.1%) | $-196.46 (-66.0%) |
| **All** | 495 | $+38.78 (+0.8%) | $+114.97 (+0.9%) | $+126.24 (+1.0%) | $+205.00 (+0.8%) | $+288.62 (+1.2%) | $+250.82 (+0.5%) | $+425.82 (+1.0%) |

## Entry timing (same bets, $10, entered closer to the close)

| Entered | Bets placed | Won | P&L | Return |
|---|---|---|---|---|
| As now (first chance, up to 24h) | 492 | 444 | $+57.86 | +1.2% |
| 12h before close | 260 | 232 | $-16.42 | -0.7% |
| 6h before close | 176 | 156 | $-63.90 | -3.7% |
| 2h before close | 85 | 76 | $-22.72 | -2.8% |

Only bets logged after Dec 5 with all three checkpoints (492 so far). 'late' entries keep their real price.

## Rule variants (favorite rule, settled bets, $10 each)

| Rule | Bets | Won | P&L | Return |
|---|---|---|---|---|
| Current rule (ex Truth Social) | 491 | 445 | $+102.82 | +2.2% |
| Price 80-95c only | 211 | 196 | $+76.83 | +3.8% |
| Rain: 'no rain' only | 386 | 350 | $+63.79 | +1.7% |
| One bet per event on clustered markets | 397 | 359 | $+119.42 | +3.1% |
| All three filters | 126 | 115 | $+29.99 | +2.5% |

Slip = average price paid above the signal price, in cents (the edge is only ~3-4c, so 1-2c of slip is a lot).
Filled = share of the target dollars that could actually be bought within 5 price levels (one-shot) or within the split rules.
