# Data-release markets: are they mispriced? (backtest)

6973 settled markets in 631 events, 130 series. $10 bets at the real bid/ask, after fees. 'loser' = chance the result is really a loss (resampling whole events).

## Jobs

2064 markets, 188 events, 5 series, 2025-06 to 2026-12. Median bid-ask gap 24h before close: 4c (only 47% of markets at 5c or less).

Calibration 24h before close (market mid vs how often YES actually happened):

| Mid price | Markets | Avg mid | YES happened |
|---|---|---|---|
| (0.0, 0.05] | 357 | 2c | 1% |
| (0.05, 0.15] | 203 | 9c | 9% |
| (0.15, 0.3] | 165 | 22c | 20% |
| (0.3, 0.5] | 221 | 42c | 35% |
| (0.5, 0.7] | 181 | 60c | 53% |
| (0.7, 0.85] | 161 | 78c | 75% |
| (0.85, 0.95] | 200 | 91c | 90% |
| (0.95, 1.0] | 168 | 97c | 98% |

| Strategy | 72h before | 24h before | 6h before | 1h before |
|---|---|---|---|---|
| Favorite 70-98c, gap <= 5c | 436 bets / 125 events: won 83%, -4.6% (loser 93%) | 510 bets / 135 events: won 83%, -5.7% (loser 99%) | 499 bets / 131 events: won 83%, -7.1% (loser 100%) | 405 bets / 112 events: won 84%, -5.7% (loser 98%) |
| Favorite 70-98c, gap <= 10c | 652 bets / 149 events: won 85%, -3.1% (loser 92%) | 731 bets / 162 events: won 84%, -5.3% (loser 100%) | 671 bets / 155 events: won 83%, -6.5% (loser 100%) | 605 bets / 140 events: won 83%, -7.3% (loser 100%) |
| Favorite 85-97c, gap <= 10c | 342 bets / 141 events: won 89%, -3.5% (loser 96%) | 398 bets / 154 events: won 88%, -4.8% (loser 100%) | 380 bets / 147 events: won 88%, -5.0% (loser 99%) | 328 bets / 127 events: won 88%, -5.1% (loser 99%) |
| Longshot 3-30c, gap <= 10c | 782 bets / 151 events: won 10%, -40.2% (loser 100%) | 950 bets / 171 events: won 10%, -34.0% (loser 100%) | 912 bets / 168 events: won 11%, -27.0% (loser 98%) | 866 bets / 169 events: won 10%, -36.0% (loser 100%) |
| Middle 30-70c, gap <= 10c | 556 bets / 141 events: won 46%, -8.0% (loser 100%) | 529 bets / 149 events: won 48%, -3.8% (loser 97%) | 467 bets / 133 events: won 48%, -4.0% (loser 96%) | 408 bets / 117 events: won 49%, -2.1% (loser 76%) |

## CPI family

1219 markets, 109 events, 8 series, 2025-06 to 2026-11. Median bid-ask gap 24h before close: 2c (only 68% of markets at 5c or less).

Calibration 24h before close (market mid vs how often YES actually happened):

| Mid price | Markets | Avg mid | YES happened |
|---|---|---|---|
| (0.0, 0.05] | 432 | 1c | 0% |
| (0.05, 0.15] | 88 | 9c | 7% |
| (0.15, 0.3] | 43 | 22c | 9% |
| (0.3, 0.5] | 87 | 40c | 37% |
| (0.5, 0.7] | 36 | 60c | 58% |
| (0.7, 0.85] | 32 | 78c | 78% |
| (0.85, 0.95] | 64 | 91c | 94% |
| (0.95, 1.0] | 173 | 98c | 97% |

| Strategy | 72h before | 24h before | 6h before | 1h before |
|---|---|---|---|---|
| Favorite 70-98c, gap <= 5c | 223 bets / 90 events: won 94%, +3.5% (loser 5%) | 254 bets / 96 events: won 92%, +1.6% (loser 24%) | 207 bets / 93 events: won 92%, +2.6% (loser 18%) | 189 bets / 87 events: won 91%, +1.3% (loser 34%) |
| Favorite 70-98c, gap <= 10c | 268 bets / 100 events: won 93%, +3.5% (loser 4%) | 287 bets / 102 events: won 92%, +1.6% (loser 23%) | 261 bets / 101 events: won 92%, +2.3% (loser 16%) | 249 bets / 100 events: won 92%, +2.2% (loser 18%) |
| Favorite 85-97c, gap <= 10c | 181 bets / 94 events: won 94%, +0.6% (loser 37%) | 184 bets / 95 events: won 94%, +1.1% (loser 28%) | 164 bets / 93 events: won 92%, -1.2% (loser 63%) | 154 bets / 91 events: won 93%, -0.5% (loser 53%) |
| Longshot 3-30c, gap <= 10c | 405 bets / 102 events: won 4%, -56.5% (loser 100%) | 429 bets / 104 events: won 5%, -54.5% (loser 100%) | 480 bets / 105 events: won 5%, -46.7% (loser 98%) | 453 bets / 104 events: won 4%, -54.4% (loser 99%) |
| Middle 30-70c, gap <= 10c | 215 bets / 91 events: won 47%, -11.2% (loser 100%) | 215 bets / 88 events: won 47%, -9.9% (loser 100%) | 180 bets / 81 events: won 47%, -11.8% (loser 100%) | 164 bets / 75 events: won 47%, -11.2% (loser 100%) |

## CA credit card spend

940 markets, 88 events, 36 series, 2026-09 to 2026-11. Median bid-ask gap 24h before close: 5c (only 40% of markets at 5c or less).

Calibration 24h before close (market mid vs how often YES actually happened):

| Mid price | Markets | Avg mid | YES happened |
|---|---|---|---|
| (0.0, 0.05] | 230 | 2c | 6% |
| (0.05, 0.15] | 76 | 9c | 16% |
| (0.15, 0.3] | 28 | 24c | 29% |
| (0.3, 0.5] | 88 | 45c | 23% |
| (0.5, 0.7] | 27 | 58c | 100% |
| (0.7, 0.85] | 31 | 79c | 100% |
| (0.85, 0.95] | 70 | 91c | 100% |
| (0.95, 1.0] | 179 | 98c | 100% |

| Strategy | 72h before | 24h before | 6h before | 1h before |
|---|---|---|---|---|
| Favorite 70-98c, gap <= 5c | 134 bets / 57 events: won 87%, -8.0% (loser 99%) | 54 bets / 37 events: won 81%, -12.1% (loser 100%) | 25 bets / 16 events: won 100%, +3.0% (loser 0%) | 26 bets / 14 events: won 100%, +3.0% (loser 0%) |
| Favorite 70-98c, gap <= 10c | 161 bets / 60 events: won 87%, -7.3% (loser 99%) | 87 bets / 43 events: won 83%, -11.6% (loser 100%) | 36 bets / 20 events: won 100%, +3.4% (loser 0%) | 35 bets / 20 events: won 100%, +3.1% (loser 0%) |
| Favorite 85-97c, gap <= 10c | 86 bets / 51 events: won 85%, -10.4% (loser 100%) | 50 bets / 34 events: won 76%, -19.5% (loser 100%) | 22 bets / 14 events: won 100%, +4.5% (loser 0%) | 16 bets / 9 events: won 100%, +4.7% (loser 0%) |
| Longshot 3-30c, gap <= 10c | 215 bets / 65 events: won 14%, +164.9% (loser 0%) | 268 bets / 69 events: won 6%, -18.5% (loser 77%) | 164 bets / 62 events: won 0%, -100.0% (loser 100%) | 152 bets / 60 events: won 0%, -100.0% (loser 100%) |
| Middle 30-70c, gap <= 10c | 32 bets / 16 events: won 47%, -12.4% (loser 90%) | 11 bets / 6 events: won 55%, +10.3% (loser 34%) | - | - |

## CA point of sale

801 markets, 85 events, 31 series, 2026-09 to 2026-12. Median bid-ask gap 24h before close: 1c (only 58% of markets at 5c or less).

Calibration 24h before close (market mid vs how often YES actually happened):

| Mid price | Markets | Avg mid | YES happened |
|---|---|---|---|
| (0.0, 0.05] | 211 | 1c | 3% |
| (0.05, 0.15] | 21 | 9c | 5% |
| (0.15, 0.3] | 11 | 19c | 0% |
| (0.3, 0.5] | 13 | 42c | 23% |
| (0.5, 0.7] | 14 | 58c | 86% |
| (0.7, 0.85] | 13 | 79c | 100% |
| (0.85, 0.95] | 15 | 90c | 100% |
| (0.95, 1.0] | 252 | 99c | 100% |

| Strategy | 72h before | 24h before | 6h before | 1h before |
|---|---|---|---|---|
| Favorite 70-98c, gap <= 5c | 254 bets / 67 events: won 97%, +1.5% (loser 11%) | 48 bets / 36 events: won 96%, -0.1% (loser 48%) | 17 bets / 16 events: won 100%, +2.1% (loser 0%) | 20 bets / 19 events: won 100%, +2.1% (loser 0%) |
| Favorite 70-98c, gap <= 10c | 291 bets / 71 events: won 96%, +0.6% (loser 32%) | 61 bets / 46 events: won 95%, -0.1% (loser 49%) | 29 bets / 27 events: won 100%, +2.2% (loser 0%) | 30 bets / 26 events: won 100%, +2.7% (loser 0%) |
| Favorite 85-97c, gap <= 10c | 165 bets / 65 events: won 97%, +2.5% (loser 8%) | 34 bets / 30 events: won 97%, +3.0% (loser 19%) | 6 bets / 6 events: won 100%, +3.5% (loser 0%) | 9 bets / 9 events: won 100%, +4.7% (loser 0%) |
| Longshot 3-30c, gap <= 10c | 320 bets / 74 events: won 2%, -73.1% (loser 100%) | 100 bets / 56 events: won 2%, -71.0% (loser 100%) | 134 bets / 60 events: won 1%, -93.0% (loser 100%) | 114 bets / 56 events: won 0%, -100.0% (loser 100%) |
| Middle 30-70c, gap <= 10c | 32 bets / 18 events: won 53%, +12.6% (loser 13%) | 12 bets / 7 events: won 50%, +0.4% (loser 53%) | - | 2 bets / 1 events: won 50%, -25.9% (loser 100%) |

## Other econ

638 markets, 43 events, 4 series, 2025-07 to 2026-12. Median bid-ask gap 24h before close: 2c (only 56% of markets at 5c or less).

Calibration 24h before close (market mid vs how often YES actually happened):

| Mid price | Markets | Avg mid | YES happened |
|---|---|---|---|
| (0.0, 0.05] | 120 | 2c | 0% |
| (0.05, 0.15] | 33 | 10c | 3% |
| (0.15, 0.3] | 52 | 22c | 10% |
| (0.3, 0.5] | 70 | 43c | 29% |
| (0.5, 0.7] | 49 | 59c | 71% |
| (0.7, 0.85] | 49 | 77c | 88% |
| (0.85, 0.95] | 56 | 91c | 91% |
| (0.95, 1.0] | 104 | 98c | 100% |

| Strategy | 72h before | 24h before | 6h before | 1h before |
|---|---|---|---|---|
| Favorite 70-98c, gap <= 5c | 195 bets / 28 events: won 92%, +3.5% (loser 15%) | 150 bets / 31 events: won 93%, +3.3% (loser 16%) | 86 bets / 24 events: won 88%, -2.0% (loser 61%) | 100 bets / 27 events: won 87%, -4.7% (loser 80%) |
| Favorite 70-98c, gap <= 10c | 250 bets / 33 events: won 92%, +3.3% (loser 13%) | 196 bets / 32 events: won 92%, +3.4% (loser 10%) | 117 bets / 30 events: won 90%, -0.2% (loser 48%) | 138 bets / 31 events: won 89%, -0.6% (loser 53%) |
| Favorite 85-97c, gap <= 10c | 133 bets / 32 events: won 93%, +0.9% (loser 38%) | 96 bets / 30 events: won 97%, +4.3% (loser 8%) | 59 bets / 28 events: won 92%, -2.1% (loser 61%) | 63 bets / 27 events: won 92%, -1.7% (loser 57%) |
| Longshot 3-30c, gap <= 10c | 264 bets / 34 events: won 7%, -58.5% (loser 100%) | 222 bets / 34 events: won 5%, -67.3% (loser 100%) | 163 bets / 35 events: won 7%, -36.2% (loser 86%) | 198 bets / 38 events: won 7%, -32.7% (loser 82%) |
| Middle 30-70c, gap <= 10c | 159 bets / 27 events: won 47%, -8.8% (loser 99%) | 125 bets / 28 events: won 49%, -7.1% (loser 96%) | 58 bets / 16 events: won 45%, -20.4% (loser 100%) | 74 bets / 18 events: won 45%, -12.9% (loser 96%) |

## CA app downloads

566 markets, 60 events, 22 series, 2026-09 to 2026-11. Median bid-ask gap 24h before close: 2c (only 39% of markets at 5c or less).

Calibration 24h before close (market mid vs how often YES actually happened):

| Mid price | Markets | Avg mid | YES happened |
|---|---|---|---|
| (0.0, 0.05] | 122 | 1c | 0% |
| (0.05, 0.15] | 11 | 11c | 0% |
| (0.15, 0.3] | 4 | 22c | 0% |
| (0.3, 0.5] | 6 | 43c | 0% |
| (0.5, 0.7] | 4 | 56c | 100% |
| (0.7, 0.85] | 4 | 80c | 100% |
| (0.85, 0.95] | 8 | 91c | 100% |
| (0.95, 1.0] | 111 | 99c | 100% |

| Strategy | 72h before | 24h before | 6h before | 1h before |
|---|---|---|---|---|
| Favorite 70-98c, gap <= 5c | 27 bets / 15 events: won 100%, +2.3% (loser 0%) | 6 bets / 6 events: won 100%, +2.0% (loser 0%) | - | - |
| Favorite 70-98c, gap <= 10c | 32 bets / 18 events: won 100%, +2.5% (loser 0%) | 8 bets / 7 events: won 100%, +2.6% (loser 0%) | 3 bets / 3 events: won 100%, +3.5% (loser 0%) | 3 bets / 3 events: won 100%, +2.1% (loser 0%) |
| Favorite 85-97c, gap <= 10c | 7 bets / 6 events: won 100%, +4.9% (loser 0%) | 3 bets / 3 events: won 100%, +3.8% (loser 0%) | 1 bets / 1 events: won 100%, +7.0% (loser 0%) | 1 bets / 1 events: won 100%, +2.8% (loser 0%) |
| Longshot 3-30c, gap <= 10c | 87 bets / 30 events: won 0%, -100.0% (loser 100%) | 54 bets / 23 events: won 0%, -100.0% (loser 100%) | 119 bets / 40 events: won 0%, -100.0% (loser 100%) | 121 bets / 39 events: won 0%, -100.0% (loser 100%) |
| Middle 30-70c, gap <= 10c | - | - | - | - |

## CA foot traffic

413 markets, 36 events, 13 series, 2026-08 to 2026-11. Median bid-ask gap 24h before close: 6c (only 31% of markets at 5c or less).

Calibration 24h before close (market mid vs how often YES actually happened):

| Mid price | Markets | Avg mid | YES happened |
|---|---|---|---|
| (0.0, 0.05] | 96 | 2c | 0% |
| (0.05, 0.15] | 22 | 11c | 0% |
| (0.15, 0.3] | 24 | 23c | 0% |
| (0.3, 0.5] | 37 | 45c | 8% |
| (0.5, 0.7] | 9 | 54c | 100% |
| (0.7, 0.85] | 15 | 79c | 100% |
| (0.85, 0.95] | 11 | 88c | 100% |
| (0.95, 1.0] | 43 | 98c | 100% |

| Strategy | 72h before | 24h before | 6h before | 1h before |
|---|---|---|---|---|
| Favorite 70-98c, gap <= 5c | 59 bets / 21 events: won 100%, +6.4% (loser 0%) | 11 bets / 6 events: won 100%, +3.5% (loser 0%) | 4 bets / 3 events: won 100%, +2.3% (loser 0%) | 5 bets / 3 events: won 100%, +2.8% (loser 0%) |
| Favorite 70-98c, gap <= 10c | 103 bets / 26 events: won 96%, +3.5% (loser 5%) | 17 bets / 7 events: won 100%, +9.2% (loser 0%) | 5 bets / 4 events: won 100%, +2.2% (loser 0%) | 7 bets / 4 events: won 100%, +5.6% (loser 0%) |
| Favorite 85-97c, gap <= 10c | 55 bets / 19 events: won 96%, +3.0% (loser 11%) | 6 bets / 3 events: won 100%, +10.2% (loser 0%) | 1 bets / 1 events: won 100%, +3.8% (loser 0%) | 2 bets / 1 events: won 100%, +4.3% (loser 0%) |
| Longshot 3-30c, gap <= 10c | 155 bets / 29 events: won 1%, -91.0% (loser 100%) | 63 bets / 22 events: won 0%, -100.0% (loser 100%) | 63 bets / 20 events: won 0%, -100.0% (loser 100%) | 71 bets / 21 events: won 0%, -100.0% (loser 100%) |
| Middle 30-70c, gap <= 10c | 25 bets / 11 events: won 48%, -5.2% (loser 68%) | 3 bets / 1 events: won 33%, -44.6% (loser 100%) | - | - |

## CA ad spend

332 markets, 22 events, 11 series, 2026-10 to 2026-11. Median bid-ask gap 24h before close: 1c (only 68% of markets at 5c or less).

Calibration 24h before close (market mid vs how often YES actually happened):

| Mid price | Markets | Avg mid | YES happened |
|---|---|---|---|
| (0.0, 0.05] | 127 | 2c | 0% |
| (0.05, 0.15] | 28 | 9c | 0% |
| (0.15, 0.3] | 18 | 22c | 0% |
| (0.3, 0.5] | 7 | 39c | 14% |
| (0.5, 0.7] | 4 | 64c | 75% |
| (0.7, 0.85] | 19 | 80c | 100% |
| (0.85, 0.95] | 22 | 91c | 100% |
| (0.95, 1.0] | 100 | 98c | 100% |

| Strategy | 72h before | 24h before | 6h before | 1h before |
|---|---|---|---|---|
| Favorite 70-98c, gap <= 5c | 57 bets / 15 events: won 100%, +3.4% (loser 0%) | 62 bets / 9 events: won 100%, +2.3% (loser 0%) | 40 bets / 7 events: won 100%, +2.4% (loser 0%) | 35 bets / 8 events: won 100%, +2.6% (loser 0%) |
| Favorite 70-98c, gap <= 10c | 78 bets / 16 events: won 97%, +1.3% (loser 27%) | 85 bets / 10 events: won 100%, +3.3% (loser 0%) | 47 bets / 9 events: won 100%, +3.3% (loser 0%) | 42 bets / 8 events: won 100%, +3.0% (loser 0%) |
| Favorite 85-97c, gap <= 10c | 38 bets / 9 events: won 97%, +2.7% (loser 20%) | 33 bets / 9 events: won 100%, +5.8% (loser 0%) | 15 bets / 8 events: won 100%, +6.6% (loser 0%) | 15 bets / 7 events: won 100%, +5.1% (loser 0%) |
| Longshot 3-30c, gap <= 10c | 94 bets / 18 events: won 2%, -84.7% (loser 100%) | 120 bets / 20 events: won 0%, -100.0% (loser 100%) | 109 bets / 18 events: won 0%, -100.0% (loser 100%) | 96 bets / 18 events: won 0%, -100.0% (loser 100%) |
| Middle 30-70c, gap <= 10c | 6 bets / 3 events: won 50%, -0.0% (loser 59%) | 4 bets / 2 events: won 50%, -17.0% (loser 100%) | 8 bets / 3 events: won 50%, -12.2% (loser 100%) | 2 bets / 1 events: won 50%, +6.4% (loser 0%) |

Read with care: one bet per market per strategy and time; markets in one event are related, which the 'loser' figure allows for. Wide gaps mean the 5c-gap versions often have few bets.
