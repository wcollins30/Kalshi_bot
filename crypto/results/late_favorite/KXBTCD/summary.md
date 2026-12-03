# Late-favorite backtest: KXBTCD

Run 2026-12-03T15:59Z. Paper only. Last 90 days. Buy at the ask (NO ask = 1 - YES bid), $10 per trade, Kalshi taker fee 0.07 x C x P x (1-P) rounded up per order. Markets analysed: 13771.

## How often does the favorite win? (calibration)
Each row: every market where a side's ask was in that band at that checkpoint. Edge = win rate minus break-even (price + fee per contract). Positive edge = money.

| Min left | Price band | Trades | Win rate | Break-even | Edge | P&L per $100 risked |
|---|---|---|---|---|---|---|
| 2 | 60-69c | 142 | 63.4% | 66.1% | -2.7 pts | $-4.0 |
| 2 | 70-74c | 82 | 69.5% | 73.5% | -4.0 pts | $-5.6 |
| 2 | 75-79c | 97 | 71.1% | 78.4% | -7.3 pts | $-9.3 |
| 2 | 80-84c | 103 | 84.5% | 83.0% | +1.4 pts | $+1.8 |
| 2 | 85-89c | 144 | 88.2% | 87.9% | +0.3 pts | $+0.4 |
| 2 | 90-94c | 206 | 90.8% | 92.9% | -2.1 pts | $-2.2 |
| 2 | 95-98c | 491 | 95.9% | 97.2% | -1.3 pts | $-1.3 |
| 5 | 60-69c | 260 | 65.4% | 66.5% | -1.1 pts | $-1.6 |
| 5 | 70-74c | 176 | 74.4% | 73.5% | +0.9 pts | $+1.2 |
| 5 | 75-79c | 177 | 81.4% | 78.3% | +3.1 pts | $+4.1 |
| 5 | 80-84c | 227 | 81.1% | 83.2% | -2.1 pts | $-2.5 |
| 5 | 85-89c | 272 | 89.7% | 87.9% | +1.8 pts | $+2.0 |
| 5 | 90-94c | 419 | 89.0% | 92.7% | -3.7 pts | $-4.1 |
| 5 | 95-98c | 879 | 97.2% | 97.2% | -0.0 pts | $-0.0 |
| 10 | 60-69c | 488 | 64.5% | 66.5% | -1.9 pts | $-2.9 |
| 10 | 70-74c | 239 | 76.6% | 73.3% | +3.2 pts | $+4.4 |
| 10 | 75-79c | 255 | 79.6% | 78.4% | +1.2 pts | $+1.3 |
| 10 | 80-84c | 317 | 85.2% | 83.1% | +2.0 pts | $+2.6 |
| 10 | 85-89c | 419 | 88.8% | 88.0% | +0.8 pts | $+0.9 |
| 10 | 90-94c | 662 | 92.3% | 92.8% | -0.5 pts | $-0.6 |
| 10 | 95-98c | 1332 | 97.7% | 97.1% | +0.6 pts | $+0.6 |
| 15 | 60-69c | 568 | 66.7% | 66.3% | +0.4 pts | $+0.6 |
| 15 | 70-74c | 314 | 76.4% | 73.4% | +3.0 pts | $+4.1 |
| 15 | 75-79c | 359 | 81.1% | 78.3% | +2.8 pts | $+3.7 |
| 15 | 80-84c | 404 | 85.9% | 83.1% | +2.7 pts | $+3.2 |
| 15 | 85-89c | 527 | 86.1% | 88.0% | -1.9 pts | $-2.1 |
| 15 | 90-94c | 863 | 93.6% | 92.8% | +0.8 pts | $+0.9 |
| 15 | 95-98c | 1678 | 97.6% | 97.1% | +0.4 pts | $+0.4 |
| 20 | 60-69c | 664 | 67.3% | 66.3% | +1.1 pts | $+1.6 |
| 20 | 70-74c | 352 | 72.4% | 73.5% | -1.1 pts | $-1.6 |
| 20 | 75-79c | 419 | 77.8% | 78.4% | -0.6 pts | $-0.9 |
| 20 | 80-84c | 448 | 81.7% | 83.2% | -1.5 pts | $-1.8 |
| 20 | 85-89c | 658 | 87.8% | 87.8% | +0.1 pts | $+0.1 |
| 20 | 90-94c | 983 | 94.8% | 92.8% | +2.0 pts | $+2.1 |
| 20 | 95-98c | 1892 | 97.4% | 97.1% | +0.2 pts | $+0.2 |
| 30 | 60-69c | 805 | 67.5% | 66.1% | +1.3 pts | $+2.0 |
| 30 | 70-74c | 424 | 70.8% | 73.5% | -2.8 pts | $-3.6 |
| 30 | 75-79c | 529 | 77.9% | 78.2% | -0.3 pts | $-0.5 |
| 30 | 80-84c | 553 | 81.4% | 83.1% | -1.7 pts | $-2.1 |
| 30 | 85-89c | 747 | 86.7% | 88.0% | -1.3 pts | $-1.5 |
| 30 | 90-94c | 1243 | 93.6% | 92.8% | +0.8 pts | $+0.9 |
| 30 | 95-98c | 2299 | 96.6% | 97.1% | -0.5 pts | $-0.5 |

## Strategy: buy whenever a side is at ~80c (77-83c ask)
- 2 min left: 146 trades, won 116 (79.5%); avg price 79.9c, break-even win rate 81.0%; risked $1,419, P&L $-27.22 (-1.9% of money risked)
  - Luck check: 5th pct $-123, median $-26, 95th pct $66; chance of a loss 68%
  - first half (2026-09-07 to 2026-10-22): 73 trades, win 82.2%, P&L $9.53 (+1.3%)
  - second half (2026-10-22 to 2026-12-03): 73 trades, win 76.7%, P&L $-36.75 (-5.2%)
  - Worst drawdown $-59.15; longest losing streak 3
  - By month: 2026-09 $-8, 2026-10 $2, 2026-11 $-37, 2026-12 $15
- 5 min left: 285 trades, won 231 (81.1%); avg price 80.2c, break-even win rate 81.4%; risked $2,783, P&L $-10.73 (-0.4% of money risked)
  - Luck check: 5th pct $-137, median $-7, 95th pct $112; chance of a loss 53%
  - first half (2026-09-04 to 2026-10-22): 142 trades, win 78.9%, P&L $-43.28 (-3.1%)
  - second half (2026-10-23 to 2026-12-03): 143 trades, win 83.2%, P&L $32.55 (+2.3%)
  - Worst drawdown $-107.34; longest losing streak 3
  - By month: 2026-09 $-56, 2026-10 $5, 2026-11 $37, 2026-12 $4
- 10 min left: 411 trades, won 352 (85.6%); avg price 80.1c, break-even win rate 81.3%; risked $4,008, P&L $216.36 (+5.4% of money risked)
  - Luck check: 5th pct $64, median $215, 95th pct $356; chance of a loss 1%
  - first half (2026-09-04 to 2026-10-22): 205 trades, win 86.3%, P&L $125.16 (+6.3%)
  - second half (2026-10-22 to 2026-12-03): 206 trades, win 85.0%, P&L $91.20 (+4.5%)
  - Worst drawdown $-64.23; longest losing streak 2
  - By month: 2026-09 $134, 2026-10 $7, 2026-11 $76, 2026-12 $-0
- 15 min left: 543 trades, won 448 (82.5%); avg price 80.1c, break-even win rate 81.2%; risked $5,291, P&L $85.09 (+1.6% of money risked)
  - Luck check: 5th pct $-94, median $91, 95th pct $261; chance of a loss 21%
  - first half (2026-09-04 to 2026-10-19): 271 trades, win 86.3%, P&L $164.44 (+6.2%)
  - second half (2026-10-20 to 2026-12-03): 272 trades, win 78.7%, P&L $-79.35 (-3.0%)
  - Worst drawdown $-124.57; longest losing streak 3
  - By month: 2026-09 $89, 2026-10 $43, 2026-11 $-71, 2026-12 $25
- 20 min left: 618 trades, won 501 (81.1%); avg price 80.0c, break-even win rate 81.1%; risked $6,018, P&L $-5.97 (-0.1% of money risked)
  - Luck check: 5th pct $-208, median $-3, 95th pct $187; chance of a loss 51%
  - first half (2026-09-04 to 2026-10-23): 309 trades, win 82.2%, P&L $32.21 (+1.1%)
  - second half (2026-10-23 to 2026-12-03): 309 trades, win 79.9%, P&L $-38.18 (-1.3%)
  - Worst drawdown $-163.06; longest losing streak 4
  - By month: 2026-09 $20, 2026-10 $-22, 2026-11 $5, 2026-12 $-9
- 30 min left: 742 trades, won 596 (80.3%); avg price 80.0c, break-even win rate 81.1%; risked $7,224, P&L $-71.53 (-1.0% of money risked)
  - Luck check: 5th pct $-277, median $-67, 95th pct $145; chance of a loss 70%
  - first half (2026-09-04 to 2026-10-21): 371 trades, win 83.0%, P&L $84.70 (+2.3%)
  - second half (2026-10-21 to 2026-12-03): 371 trades, win 77.6%, P&L $-156.23 (-4.3%)
  - Worst drawdown $-163.37; longest losing streak 5
  - By month: 2026-09 $31, 2026-10 $-23, 2026-11 $-42, 2026-12 $-37

## Strategy: never buy below 60c (buy the favorite whenever its ask is 60-95c)
- 2 min left: 836 trades, won 677 (81.0%); avg price 81.9c, break-even win rate 82.9%; risked $8,079, P&L $-200.00 (-2.5% of money risked)
  - Luck check: 5th pct $-437, median $-197, 95th pct $29; chance of a loss 92%
  - first half (2026-09-04 to 2026-10-22): 418 trades, win 80.4%, P&L $-150.37 (-3.7%)
  - second half (2026-10-23 to 2026-12-03): 418 trades, win 81.6%, P&L $-49.63 (-1.2%)
  - Worst drawdown $-305.53; longest losing streak 3
  - By month: 2026-09 $-137, 2026-10 $22, 2026-11 $-102, 2026-12 $16
- 5 min left: 1672 trades, won 1379 (82.5%); avg price 82.3c, break-even win rate 83.3%; risked $16,163, P&L $-128.22 (-0.8% of money risked)
  - Luck check: 5th pct $-439, median $-131, 95th pct $191; chance of a loss 75%
  - first half (2026-09-04 to 2026-10-22): 836 trades, win 82.3%, P&L $-117.12 (-1.4%)
  - second half (2026-10-22 to 2026-12-03): 836 trades, win 82.7%, P&L $-11.10 (-0.1%)
  - Worst drawdown $-339.30; longest losing streak 3
  - By month: 2026-09 $-84, 2026-10 $-132, 2026-11 $107, 2026-12 $-19
- 10 min left: 2610 trades, won 2176 (83.4%); avg price 82.0c, break-even win rate 83.0%; risked $25,232, P&L $101.64 (+0.4% of money risked)
  - Luck check: 5th pct $-281, median $102, 95th pct $504; chance of a loss 33%
  - first half (2026-09-04 to 2026-10-22): 1305 trades, win 82.7%, P&L $-72.06 (-0.6%)
  - second half (2026-10-22 to 2026-12-03): 1305 trades, win 84.1%, P&L $173.70 (+1.4%)
  - Worst drawdown $-275.80; longest losing streak 4
  - By month: 2026-09 $61, 2026-10 $-171, 2026-11 $205, 2026-12 $7
- 15 min left: 3297 trades, won 2771 (84.0%); avg price 82.1c, break-even win rate 83.1%; risked $31,864, P&L $398.81 (+1.3% of money risked)
  - Luck check: 5th pct $-22, median $408, 95th pct $832; chance of a loss 6%
  - first half (2026-09-04 to 2026-10-22): 1648 trades, win 83.9%, P&L $144.31 (+0.9%)
  - second half (2026-10-22 to 2026-12-03): 1649 trades, win 84.2%, P&L $254.50 (+1.6%)
  - Worst drawdown $-172.44; longest losing streak 4
  - By month: 2026-09 $263, 2026-10 $-75, 2026-11 $243, 2026-12 $-32
- 20 min left: 3838 trades, won 3209 (83.6%); avg price 82.1c, break-even win rate 83.2%; risked $37,076, P&L $187.73 (+0.5% of money risked)
  - Luck check: 5th pct $-289, median $189, 95th pct $634; chance of a loss 26%
  - first half (2026-09-04 to 2026-10-22): 1919 trades, win 84.2%, P&L $278.49 (+1.5%)
  - second half (2026-10-22 to 2026-12-03): 1919 trades, win 83.1%, P&L $-90.76 (-0.5%)
  - Worst drawdown $-371.66; longest losing streak 3
  - By month: 2026-09 $321, 2026-10 $-112, 2026-11 $73, 2026-12 $-94
- 30 min left: 4673 trades, won 3865 (82.7%); avg price 82.1c, break-even win rate 83.2%; risked $45,163, P&L $-196.36 (-0.4% of money risked)
  - Luck check: 5th pct $-698, median $-190, 95th pct $357; chance of a loss 72%
  - first half (2026-09-04 to 2026-10-22): 2336 trades, win 82.4%, P&L $-263.65 (-1.2%)
  - second half (2026-10-22 to 2026-12-03): 2337 trades, win 83.0%, P&L $67.29 (+0.3%)
  - Worst drawdown $-451.10; longest losing streak 5
  - By month: 2026-09 $28, 2026-10 $-320, 2026-11 $174, 2026-12 $-77

## Strategy: first time a side's ask hits 80-85c in the last 30 minutes (one trade per market)
- first touch: 4304 trades, won 3574 (83.0%); avg price 82.5c, break-even win rate 83.5%; risked $41,919, P&L $-226.06 (-0.5% of money risked)
  - Luck check: 5th pct $-719, median $-230, 95th pct $210; chance of a loss 79%
  - first half (2026-09-04 to 2026-10-22): 2152 trades, win 83.2%, P&L $-72.67 (-0.3%)
  - second half (2026-10-22 to 2026-12-03): 2152 trades, win 82.9%, P&L $-153.39 (-0.7%)
  - Worst drawdown $-343.70; longest losing streak 4
  - By month: 2026-09 $61, 2026-10 $-166, 2026-11 $-42, 2026-12 $-79
  - By minutes left at entry: 1m: 9 trades, win 56%, $-29, 2m: 20 trades, win 75%, $-21, 3m: 25 trades, win 76%, $-22, 4m: 36 trades, win 92%, $32, 5m: 45 trades, win 84%, $4, 6m: 47 trades, win 81%, $-14, 7m: 59 trades, win 75%, $-62, 8m: 65 trades, win 88%, $34, 9m: 76 trades, win 83%, $-3, 10m: 62 trades, win 82%, $-7, 11m: 79 trades, win 78%, $-50, 12m: 81 trades, win 80%, $-32, 13m: 96 trades, win 88%, $41, 14m: 85 trades, win 89%, $60, 15m: 81 trades, win 88%, $41, 16m: 97 trades, win 82%, $-12, 17m: 122 trades, win 82%, $-19, 18m: 112 trades, win 86%, $28, 19m: 99 trades, win 85%, $17, 20m: 110 trades, win 81%, $-37, 21m: 140 trades, win 80%, $-63, 22m: 169 trades, win 85%, $25, 23m: 169 trades, win 83%, $0, 24m: 202 trades, win 88%, $102, 25m: 188 trades, win 85%, $37, 26m: 233 trades, win 85%, $50, 27m: 296 trades, win 84%, $13, 28m: 344 trades, win 84%, $10, 29m: 479 trades, win 82%, $-92, 30m: 678 trades, win 80%, $-259

## Data log
```
=== Late-favorite backtest KXBTCD, last 90 days, checkpoints [2, 5, 10, 15, 20, 30] min left ===
  series: Bitcoin price Above/below | fee quadratic x1
  /markets: 290220 markets
  /historical/markets: 1421397 markets
  settled markets in window: 386316
  example market: {'ticker': 'KXBTCD-26DEC0309-T68799.99', 'event_ticker': 'KXBTCD-26DEC0309', 'strike_type': 'greater', 'floor_strike': 68799.99, 'cap_strike': None, 'expiration_value': '52418.08', 'result': 'no', 'close_time': '2026-12-03T14:00:00Z'}
  strikes within 1.0% of final price: 31290 (coinbase used as reference 0x)
  by close hour ET: {'00': 1376, '01': 1388, '02': 1173, '03': 1178, '04': 1174, '05': 1172, '06': 1374, '07': 1371, '08': 1370, '09': 1370, '10': 1354, '11': 1376, '12': 1374, '13': 1378, '14': 1373, '15': 1378, '16': 1376, '17': 515, '18': 1375, '19': 1373, '20': 1372, '21': 1368, '22': 1366, '23': 1366}
  sampled evenly down to 20000 markets
  0/20000 markets, 30 minute quotes, 7 min elapsed
  1000/20000 markets, 29666 minute quotes, 14 min elapsed
  2000/20000 markets, 59402 minute quotes, 20 min elapsed
  3000/20000 markets, 88996 minute quotes, 26 min elapsed
  4000/20000 markets, 118584 minute quotes, 33 min elapsed
  5000/20000 markets, 148281 minute quotes, 39 min elapsed
  6000/20000 markets, 177945 minute quotes, 45 min elapsed
  7000/20000 markets, 207640 minute quotes, 52 min elapsed
  8000/20000 markets, 237317 minute quotes, 58 min elapsed
  9000/20000 markets, 267047 minute quotes, 65 min elapsed
  10000/20000 markets, 296781 minute quotes, 71 min elapsed
  11000/20000 markets, 326523 minute quotes, 77 min elapsed
  12000/20000 markets, 356245 minute quotes, 84 min elapsed
  13000/20000 markets, 385888 minute quotes, 90 min elapsed
  time budget hit after 13771 markets; analysing what we have
  candle requests 13771, empty 0, minute quotes 408772
```
