# Rain bets vs the forecast (backtest)

540 past rain bets (2026-07-15 to 2026-12-02, 37 cities), 70-98c, 1-24h before close, $10 each.
Forecast = Open-Meteo model run from the day before the bet (no peeking). Forecast says rain when its chance of rain is 50%+.

## Agree vs disagree

| Group | Bets | Won | Avg price | P&L | Return | Chance it's a loser |
|---|---|---|---|---|---|---|
| All bets | 540 | 94.1% | 90c | $213.59 | +4.1% | 0% |
| Forecast agreed | 460 | 95.9% | 91c | $212.75 | +4.8% | 0% |
| Forecast disagreed (would be vetoed) | 80 | 83.8% | 83c | $0.84 | +0.1% | 47% |
| 'Rain' bets, agreed | 47 | 89.4% | 90c | $-7.06 | -1.5% | 60% |
| 'Rain' bets, disagreed | 70 | 82.9% | 82c | $-2.76 | -0.4% | 52% |
| 'No rain' bets, agreed | 413 | 96.6% | 91c | $219.81 | +5.5% | 0% |
| 'No rain' bets, disagreed | 10 | 90.0% | 85c | $3.60 | +3.7% | 34% |

## By time before close (all bets / forecast agreed only)

| Hours | All | Agreed only |
|---|---|---|
| 1 | +3.3% (44) | +3.3% (43) |
| 6 | +7.8% (115) | +6.4% (102) |
| 12 | +2.5% (141) | +5.6% (118) |
| 24 | +3.4% (240) | +3.8% (197) |

## Other veto cut-offs (chance of rain)

Veto a 'rain' bet if the forecast chance is below T; veto a 'no rain' bet if it is above 100-T.

| T | Bets kept | Return kept | Bets vetoed | Return vetoed |
|---|---|---|---|---|
| 20% | 533 | +4.3% | 7 | -11.2% |
| 30% | 507 | +4.8% | 33 | -7.1% |
| 40% | 486 | +5.2% | 54 | -6.1% |
| 50% | 460 | +4.8% | 80 | +0.1% |
| 60% | 436 | +5.3% | 104 | -1.0% |

## Month by month (all / agreed only)

| Month | All | Agreed only |
|---|---|---|
| 2026-07 | +0.4% (72) | +2.3% (65) |
| 2026-08 | +4.1% (220) | +5.9% (185) |
| 2026-09 | +12.7% (36) | +10.8% (25) |
| 2026-11 | +4.8% (203) | +4.9% (178) |
| 2026-12 | -15.4% (9) | -25.0% (7) |

Read with care: one season of data (summer to early December). A veto only counts as real if the disagreed group loses clearly and the agreed group holds up month by month.
