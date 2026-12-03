# Late-favorite backtest: KXBTCD

Run 2026-12-03T17:37Z. Paper only. Last 90 days. Buy at the ask (NO ask = 1 - YES bid), $10 per trade, Kalshi taker fee 0.07 x C x P x (1-P) rounded up per order. Markets analysed: 7018.

## How often does the favorite win? (calibration)
Each row: every market where a side's ask was in that band at that checkpoint. Edge = win rate minus break-even (price + fee per contract). Positive edge = money.

| Min left | Price band | Trades | Win rate | Break-even | Edge | P&L per $100 risked |
|---|---|---|---|---|---|---|
| 2 | 60-69c | 73 | 65.8% | 66.1% | -0.4 pts | $-0.0 |
| 2 | 70-74c | 47 | 87.2% | 73.7% | +13.5 pts | $+18.2 |
| 2 | 75-79c | 40 | 65.0% | 78.0% | -13.0 pts | $-17.0 |
| 2 | 80-84c | 44 | 79.5% | 83.0% | -3.5 pts | $-4.3 |
| 2 | 85-89c | 65 | 86.2% | 88.1% | -2.0 pts | $-2.3 |
| 2 | 90-94c | 96 | 94.8% | 92.8% | +2.0 pts | $+2.1 |
| 2 | 95-98c | 225 | 99.1% | 97.2% | +1.9 pts | $+2.0 |
| 5 | 60-69c | 121 | 67.8% | 66.1% | +1.6 pts | $+2.9 |
| 5 | 70-74c | 68 | 70.6% | 73.5% | -2.9 pts | $-3.8 |
| 5 | 75-79c | 89 | 80.9% | 78.2% | +2.7 pts | $+3.3 |
| 5 | 80-84c | 89 | 82.0% | 82.8% | -0.8 pts | $-1.0 |
| 5 | 85-89c | 136 | 91.2% | 88.0% | +3.1 pts | $+3.6 |
| 5 | 90-94c | 225 | 92.4% | 92.9% | -0.5 pts | $-0.5 |
| 5 | 95-98c | 437 | 97.3% | 97.1% | +0.2 pts | $+0.2 |
| 10 | 60-69c | 216 | 64.4% | 66.4% | -2.0 pts | $-2.8 |
| 10 | 70-74c | 123 | 69.1% | 73.6% | -4.5 pts | $-6.1 |
| 10 | 75-79c | 109 | 80.7% | 78.6% | +2.1 pts | $+2.8 |
| 10 | 80-84c | 164 | 83.5% | 83.2% | +0.3 pts | $+0.5 |
| 10 | 85-89c | 222 | 86.5% | 88.0% | -1.5 pts | $-1.7 |
| 10 | 90-94c | 343 | 90.7% | 92.8% | -2.1 pts | $-2.4 |
| 10 | 95-98c | 720 | 97.4% | 97.3% | +0.1 pts | $+0.1 |
| 15 | 60-69c | 251 | 68.1% | 66.2% | +2.0 pts | $+3.3 |
| 15 | 70-74c | 150 | 66.0% | 73.4% | -7.4 pts | $-10.3 |
| 15 | 75-79c | 166 | 78.3% | 78.3% | -0.0 pts | $-0.1 |
| 15 | 80-84c | 197 | 80.7% | 83.1% | -2.4 pts | $-3.1 |
| 15 | 85-89c | 272 | 86.8% | 88.0% | -1.2 pts | $-1.4 |
| 15 | 90-94c | 452 | 93.1% | 92.9% | +0.2 pts | $+0.3 |
| 15 | 95-98c | 938 | 97.7% | 97.3% | +0.3 pts | $+0.3 |
| 20 | 60-69c | 302 | 66.6% | 66.2% | +0.4 pts | $+0.5 |
| 20 | 70-74c | 175 | 72.6% | 73.5% | -0.9 pts | $-1.3 |
| 20 | 75-79c | 203 | 76.4% | 78.4% | -2.0 pts | $-2.5 |
| 20 | 80-84c | 256 | 88.3% | 83.2% | +5.1 pts | $+6.1 |
| 20 | 85-89c | 308 | 89.0% | 87.7% | +1.2 pts | $+1.4 |
| 20 | 90-94c | 495 | 92.1% | 92.8% | -0.7 pts | $-0.7 |
| 20 | 95-98c | 1071 | 97.2% | 97.2% | -0.0 pts | $-0.0 |
| 30 | 60-69c | 384 | 63.3% | 66.1% | -2.9 pts | $-4.3 |
| 30 | 70-74c | 205 | 80.0% | 73.6% | +6.4 pts | $+8.9 |
| 30 | 75-79c | 267 | 78.7% | 78.3% | +0.3 pts | $+0.4 |
| 30 | 80-84c | 283 | 81.6% | 83.3% | -1.6 pts | $-1.8 |
| 30 | 85-89c | 383 | 85.6% | 88.0% | -2.4 pts | $-2.7 |
| 30 | 90-94c | 592 | 92.4% | 92.7% | -0.3 pts | $-0.3 |
| 30 | 95-98c | 1244 | 96.6% | 97.3% | -0.6 pts | $-0.6 |

## Strategy: buy whenever a side is at ~80c (77-83c ask)
- 2 min left: 61 trades, won 46 (75.4%); avg price 80.0c, break-even win rate 81.2%; risked $594, P&L $-42.28 (-7.1% of money risked)
  - Luck check: 5th pct $-111, median $-41, 95th pct $20; chance of a loss 84%
  - first half (2026-06-07 to 2026-07-20): 30 trades, win 76.7%, P&L $-16.89 (-5.8%)
  - second half (2026-07-21 to 2026-09-04): 31 trades, win 74.2%, P&L $-25.39 (-8.4%)
  - Worst drawdown $-74.20; longest losing streak 4
  - By month: 2026-06 $-11, 2026-07 $-0, 2026-08 $-41, 2026-09 $9
- 5 min left: 129 trades, won 107 (82.9%); avg price 80.2c, break-even win rate 81.3%; risked $1,259, P&L $25.12 (+2.0% of money risked)
  - Luck check: 5th pct $-62, median $26, 95th pct $106; chance of a loss 29%
  - first half (2026-06-08 to 2026-07-20): 64 trades, win 90.6%, P&L $72.11 (+11.6%)
  - second half (2026-07-20 to 2026-09-03): 65 trades, win 75.4%, P&L $-46.99 (-7.4%)
  - Worst drawdown $-64.17; longest losing streak 2
  - By month: 2026-06 $21, 2026-07 $33, 2026-08 $-19, 2026-09 $-11
- 10 min left: 207 trades, won 172 (83.1%); avg price 80.3c, break-even win rate 81.4%; risked $2,022, P&L $41.86 (+2.1% of money risked)
  - Luck check: 5th pct $-65, median $43, 95th pct $143; chance of a loss 24%
  - first half (2026-06-06 to 2026-07-13): 103 trades, win 85.4%, P&L $49.64 (+4.9%)
  - second half (2026-07-13 to 2026-09-04): 104 trades, win 80.8%, P&L $-7.78 (-0.8%)
  - Worst drawdown $-81.62; longest losing streak 2
  - By month: 2026-06 $60, 2026-07 $-22, 2026-08 $-7, 2026-09 $12
- 15 min left: 255 trades, won 201 (78.8%); avg price 80.1c, break-even win rate 81.3%; risked $2,487, P&L $-74.65 (-3.0% of money risked)
  - Luck check: 5th pct $-204, median $-74, 95th pct $52; chance of a loss 83%
  - first half (2026-06-06 to 2026-07-15): 127 trades, win 79.5%, P&L $-28.65 (-2.3%)
  - second half (2026-07-15 to 2026-09-04): 128 trades, win 78.1%, P&L $-46.00 (-3.7%)
  - Worst drawdown $-141.42; longest losing streak 3
  - By month: 2026-06 $23, 2026-07 $-64, 2026-08 $-39, 2026-09 $5
- 20 min left: 319 trades, won 265 (83.1%); avg price 80.2c, break-even win rate 81.3%; risked $3,112, P&L $67.84 (+2.2% of money risked)
  - Luck check: 5th pct $-64, median $69, 95th pct $195; chance of a loss 20%
  - first half (2026-06-06 to 2026-07-16): 159 trades, win 82.4%, P&L $21.23 (+1.4%)
  - second half (2026-07-17 to 2026-09-04): 160 trades, win 83.8%, P&L $46.61 (+3.0%)
  - Worst drawdown $-67.57; longest losing streak 3
  - By month: 2026-06 $29, 2026-07 $20, 2026-08 $16, 2026-09 $3
- 30 min left: 380 trades, won 310 (81.6%); avg price 80.2c, break-even win rate 81.3%; risked $3,708, P&L $11.83 (+0.3% of money risked)
  - Luck check: 5th pct $-146, median $12, 95th pct $159; chance of a loss 44%
  - first half (2026-06-06 to 2026-07-24): 190 trades, win 85.8%, P&L $102.04 (+5.5%)
  - second half (2026-07-24 to 2026-09-04): 190 trades, win 77.4%, P&L $-90.21 (-4.9%)
  - Worst drawdown $-127.45; longest losing streak 2
  - By month: 2026-06 $78, 2026-07 $47, 2026-08 $-113, 2026-09 $-0

## Strategy: never buy below 60c (buy the favorite whenever its ask is 60-95c)
- 2 min left: 398 trades, won 328 (82.4%); avg price 81.5c, break-even win rate 82.6%; risked $3,845, P&L $-0.55 (-0.0% of money risked)
  - Luck check: 5th pct $-157, median $2, 95th pct $152; chance of a loss 49%
  - first half (2026-06-06 to 2026-07-20): 199 trades, win 83.4%, P&L $-12.71 (-0.7%)
  - second half (2026-07-20 to 2026-09-04): 199 trades, win 81.4%, P&L $12.16 (+0.6%)
  - Worst drawdown $-97.71; longest losing streak 4
  - By month: 2026-06 $6, 2026-07 $3, 2026-08 $-21, 2026-09 $11
- 5 min left: 808 trades, won 683 (84.5%); avg price 83.0c, break-even win rate 84.0%; risked $7,802, P&L $62.99 (+0.8% of money risked)
  - Luck check: 5th pct $-144, median $72, 95th pct $275; chance of a loss 28%
  - first half (2026-06-06 to 2026-07-20): 404 trades, win 84.4%, P&L $23.71 (+0.6%)
  - second half (2026-07-20 to 2026-09-04): 404 trades, win 84.7%, P&L $39.28 (+1.0%)
  - Worst drawdown $-90.58; longest losing streak 3
  - By month: 2026-06 $39, 2026-07 $-16, 2026-08 $79, 2026-09 $-39
- 10 min left: 1277 trades, won 1047 (82.0%); avg price 82.4c, break-even win rate 83.5%; risked $12,338, P&L $-213.37 (-1.7% of money risked)
  - Luck check: 5th pct $-487, median $-207, 95th pct $61; chance of a loss 90%
  - first half (2026-06-06 to 2026-07-18): 638 trades, win 83.1%, P&L $-50.75 (-0.8%)
  - second half (2026-07-18 to 2026-09-04): 639 trades, win 80.9%, P&L $-162.62 (-2.6%)
  - Worst drawdown $-343.33; longest losing streak 3
  - By month: 2026-06 $-26, 2026-07 $-110, 2026-08 $-57, 2026-09 $-21
- 15 min left: 1610 trades, won 1334 (82.9%); avg price 82.6c, break-even win rate 83.6%; risked $15,551, P&L $-139.74 (-0.9% of money risked)
  - Luck check: 5th pct $-453, median $-140, 95th pct $170; chance of a loss 80%
  - first half (2026-06-06 to 2026-07-17): 805 trades, win 82.7%, P&L $-126.20 (-1.6%)
  - second half (2026-07-17 to 2026-09-04): 805 trades, win 83.0%, P&L $-13.54 (-0.2%)
  - Worst drawdown $-280.81; longest losing streak 4
  - By month: 2026-06 $-31, 2026-07 $-104, 2026-08 $-32, 2026-09 $27
- 20 min left: 1896 trades, won 1589 (83.8%); avg price 82.4c, break-even win rate 83.4%; risked $18,318, P&L $104.48 (+0.6% of money risked)
  - Luck check: 5th pct $-218, median $112, 95th pct $438; chance of a loss 29%
  - first half (2026-06-06 to 2026-07-17): 948 trades, win 83.9%, P&L $26.31 (+0.3%)
  - second half (2026-07-17 to 2026-09-04): 948 trades, win 83.8%, P&L $78.17 (+0.9%)
  - Worst drawdown $-161.35; longest losing streak 3
  - By month: 2026-06 $-6, 2026-07 $119, 2026-08 $10, 2026-09 $-18
- 30 min left: 2296 trades, won 1891 (82.4%); avg price 82.2c, break-even win rate 83.2%; risked $22,209, P&L $-199.77 (-0.9% of money risked)
  - Luck check: 5th pct $-565, median $-201, 95th pct $172; chance of a loss 81%
  - first half (2026-06-06 to 2026-07-18): 1148 trades, win 83.4%, P&L $85.90 (+0.8%)
  - second half (2026-07-18 to 2026-09-04): 1148 trades, win 81.4%, P&L $-285.67 (-2.6%)
  - Worst drawdown $-425.92; longest losing streak 4
  - By month: 2026-06 $70, 2026-07 $-21, 2026-08 $-300, 2026-09 $51

## Strategy: first time a side's ask hits 80-85c in the last 30 minutes (one trade per market)
- first touch: 2106 trades, won 1756 (83.4%); avg price 82.5c, break-even win rate 83.6%; risked $20,497, P&L $-30.00 (-0.1% of money risked)
  - Luck check: 5th pct $-363, median $-19, 95th pct $302; chance of a loss 54%
  - first half (2026-06-06 to 2026-07-17): 1053 trades, win 84.7%, P&L $153.89 (+1.5%)
  - second half (2026-07-17 to 2026-09-04): 1053 trades, win 82.1%, P&L $-183.89 (-1.8%)
  - Worst drawdown $-343.95; longest losing streak 3
  - By month: 2026-06 $82, 2026-07 $87, 2026-08 $-183, 2026-09 $-16
  - By minutes left at entry: 1m: 3 trades, win 100%, $6, 2m: 6 trades, win 50%, $-24, 3m: 10 trades, win 90%, $8, 4m: 21 trades, win 81%, $-5, 5m: 18 trades, win 72%, $-24, 6m: 28 trades, win 75%, $-29, 7m: 29 trades, win 76%, $-25, 8m: 30 trades, win 70%, $-50, 9m: 35 trades, win 80%, $-15, 10m: 30 trades, win 90%, $22, 11m: 26 trades, win 96%, $38, 12m: 45 trades, win 78%, $-29, 13m: 52 trades, win 85%, $9, 14m: 45 trades, win 76%, $-41, 15m: 39 trades, win 82%, $-7, 16m: 48 trades, win 77%, $-37, 17m: 48 trades, win 81%, $-11, 18m: 54 trades, win 93%, $56, 19m: 55 trades, win 73%, $-68, 20m: 84 trades, win 83%, $-2, 21m: 69 trades, win 91%, $67, 22m: 89 trades, win 85%, $23, 23m: 85 trades, win 87%, $35, 24m: 104 trades, win 86%, $26, 25m: 100 trades, win 87%, $38, 26m: 99 trades, win 85%, $13, 27m: 118 trades, win 85%, $20, 28m: 152 trades, win 82%, $-20, 29m: 231 trades, win 86%, $68, 30m: 353 trades, win 82%, $-73

## Data log
```
=== Late-favorite backtest KXBTCD, last 90 days, checkpoints [2, 5, 10, 15, 20, 30] min left ===
  series: Bitcoin price Above/below | fee quadratic x1
  window 2026-06-06 to 2026-09-04
  /markets: 290636 markets
  /historical/markets: 1421397 markets
  settled markets in window: 386654
  example market: {'ticker': 'KXBTCD-26SEP0412-T86799.99', 'event_ticker': 'KXBTCD-26SEP0412', 'strike_type': 'greater', 'floor_strike': 86799.99, 'cap_strike': None, 'expiration_value': '79430.56', 'result': 'no', 'close_time': '2026-09-04T16:00:00Z'}
  strikes within 1.0% of final price: 27045 (coinbase used as reference 85x)
  by close hour ET: {'00': 1186, '01': 1188, '02': 1024, '03': 1012, '04': 1012, '05': 1016, '06': 1182, '07': 1180, '08': 1182, '09': 1191, '10': 1190, '11': 1187, '12': 1187, '13': 1185, '14': 1181, '15': 1182, '16': 1181, '17': 452, '18': 1191, '19': 1186, '20': 1185, '21': 1190, '22': 1188, '23': 1187}
  sampled evenly down to 20000 markets
  0/20000 markets, 30 minute quotes, 7 min elapsed
  1000/20000 markets, 29827 minute quotes, 20 min elapsed
  2000/20000 markets, 59710 minute quotes, 32 min elapsed
  3000/20000 markets, 89522 minute quotes, 45 min elapsed
  4000/20000 markets, 119402 minute quotes, 57 min elapsed
  5000/20000 markets, 149146 minute quotes, 70 min elapsed
  6000/20000 markets, 178980 minute quotes, 82 min elapsed
  7000/20000 markets, 208856 minute quotes, 95 min elapsed
  time budget hit after 7023 markets; analysing what we have
  candle requests 7023, empty 5, minute quotes 209516
```
