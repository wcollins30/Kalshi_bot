# Late-favorite backtest: KXBTC15M

Run 2026-12-03T15:59Z. Paper only. Last 180 days. Buy at the ask (NO ask = 1 - YES bid), $10 per trade, Kalshi taker fee 0.07 x C x P x (1-P) rounded up per order. Markets analysed: 10170.

## How often does the favorite win? (calibration)
Each row: every market where a side's ask was in that band at that checkpoint. Edge = win rate minus break-even (price + fee per contract). Positive edge = money.

| Min left | Price band | Trades | Win rate | Break-even | Edge | P&L per $100 risked |
|---|---|---|---|---|---|---|
| 1 | 60-69c | 280 | 64.6% | 66.3% | -1.6 pts | $-2.3 |
| 1 | 70-74c | 150 | 76.7% | 73.5% | +3.1 pts | $+4.0 |
| 1 | 75-79c | 209 | 73.7% | 78.3% | -4.7 pts | $-5.9 |
| 1 | 80-84c | 225 | 87.1% | 83.3% | +3.8 pts | $+4.6 |
| 1 | 85-89c | 254 | 88.2% | 88.0% | +0.1 pts | $+0.2 |
| 1 | 90-94c | 541 | 92.1% | 92.9% | -0.9 pts | $-0.9 |
| 1 | 95-98c | 1327 | 97.4% | 97.8% | -0.5 pts | $-0.5 |
| 2 | 60-69c | 559 | 63.5% | 66.1% | -2.6 pts | $-4.1 |
| 2 | 70-74c | 361 | 68.4% | 73.4% | -5.0 pts | $-6.8 |
| 2 | 75-79c | 343 | 75.8% | 78.3% | -2.5 pts | $-2.8 |
| 2 | 80-84c | 409 | 79.0% | 83.2% | -4.2 pts | $-5.1 |
| 2 | 85-89c | 551 | 84.8% | 87.9% | -3.2 pts | $-3.6 |
| 2 | 90-94c | 1034 | 90.1% | 93.1% | -2.9 pts | $-3.3 |
| 2 | 95-98c | 2303 | 97.6% | 97.7% | -0.2 pts | $-0.2 |
| 3 | 60-69c | 841 | 64.0% | 66.1% | -2.2 pts | $-3.3 |
| 3 | 70-74c | 420 | 68.1% | 73.4% | -5.3 pts | $-7.3 |
| 3 | 75-79c | 479 | 72.4% | 78.4% | -5.9 pts | $-7.7 |
| 3 | 80-84c | 570 | 79.8% | 83.1% | -3.3 pts | $-4.1 |
| 3 | 85-89c | 712 | 84.1% | 88.0% | -3.9 pts | $-4.4 |
| 3 | 90-94c | 1406 | 92.0% | 92.9% | -0.9 pts | $-1.0 |
| 3 | 95-98c | 2696 | 97.6% | 97.7% | -0.2 pts | $-0.2 |
| 5 | 60-69c | 1271 | 60.9% | 66.1% | -5.2 pts | $-8.0 |
| 5 | 70-74c | 655 | 72.5% | 73.6% | -1.1 pts | $-1.4 |
| 5 | 75-79c | 732 | 77.9% | 78.3% | -0.5 pts | $-0.6 |
| 5 | 80-84c | 817 | 83.0% | 83.2% | -0.2 pts | $-0.2 |
| 5 | 85-89c | 1040 | 86.6% | 87.9% | -1.2 pts | $-1.4 |
| 5 | 90-94c | 1815 | 92.0% | 92.9% | -0.9 pts | $-1.0 |
| 5 | 95-98c | 2374 | 97.7% | 97.4% | +0.3 pts | $+0.3 |
| 8 | 60-69c | 2010 | 64.2% | 66.2% | -2.0 pts | $-3.1 |
| 8 | 70-74c | 1015 | 71.8% | 73.4% | -1.6 pts | $-2.3 |
| 8 | 75-79c | 1110 | 80.3% | 78.3% | +2.0 pts | $+2.5 |
| 8 | 80-84c | 1115 | 82.5% | 83.0% | -0.5 pts | $-0.6 |
| 8 | 85-89c | 1187 | 87.2% | 87.8% | -0.6 pts | $-0.7 |
| 8 | 90-94c | 1336 | 92.6% | 92.7% | -0.1 pts | $-0.1 |
| 8 | 95-98c | 673 | 97.8% | 96.8% | +0.9 pts | $+1.0 |
| 10 | 60-69c | 2588 | 64.6% | 66.1% | -1.5 pts | $-2.4 |
| 10 | 70-74c | 1253 | 72.0% | 73.4% | -1.4 pts | $-1.9 |
| 10 | 75-79c | 1135 | 77.9% | 78.2% | -0.4 pts | $-0.5 |
| 10 | 80-84c | 1046 | 81.0% | 83.0% | -2.0 pts | $-2.4 |
| 10 | 85-89c | 895 | 88.7% | 87.7% | +1.0 pts | $+1.2 |
| 10 | 90-94c | 712 | 93.0% | 92.2% | +0.7 pts | $+0.8 |
| 10 | 95-98c | 148 | 98.0% | 96.5% | +1.5 pts | $+1.6 |

## Strategy: buy whenever a side is at ~80c (77-83c ask)
- 1 min left: 303 trades, won 245 (80.9%); avg price 80.0c, break-even win rate 81.2%; risked $2,952, P&L $-11.83 (-0.4% of money risked)
  - Luck check: 5th pct $-145, median $-9, 95th pct $126; chance of a loss 54%
  - first half (2026-06-06 to 2026-09-05): 151 trades, win 80.1%, P&L $-21.63 (-1.5%)
  - second half (2026-09-05 to 2026-12-03): 152 trades, win 81.6%, P&L $9.80 (+0.7%)
  - Worst drawdown $-84.14; longest losing streak 3
  - By month: 2026-06 $-33, 2026-07 $35, 2026-08 $-23, 2026-09 $-45, 2026-10 $60, 2026-11 $-20, 2026-12 $13
- 2 min left: 513 trades, won 384 (74.9%); avg price 80.2c, break-even win rate 81.4%; risked $5,008, P&L $-400.20 (-8.0% of money risked)
  - Luck check: 5th pct $-595, median $-397, 95th pct $-205; chance of a loss 100%
  - first half (2026-06-06 to 2026-09-13): 256 trades, win 70.7%, P&L $-328.49 (-13.1%)
  - second half (2026-09-13 to 2026-12-03): 257 trades, win 79.0%, P&L $-71.71 (-2.9%)
  - Worst drawdown $-439.97; longest losing streak 4
  - By month: 2026-06 $-121, 2026-07 $-21, 2026-08 $-50, 2026-09 $-169, 2026-10 $-22, 2026-11 $-26, 2026-12 $8
- 3 min left: 744 trades, won 572 (76.9%); avg price 80.1c, break-even win rate 81.3%; risked $7,254, P&L $-390.30 (-5.4% of money risked)
  - Luck check: 5th pct $-619, median $-395, 95th pct $-175; chance of a loss 100%
  - first half (2026-06-06 to 2026-09-11): 372 trades, win 75.0%, P&L $-282.13 (-7.8%)
  - second half (2026-09-12 to 2026-12-03): 372 trades, win 78.8%, P&L $-108.17 (-3.0%)
  - Worst drawdown $-415.84; longest losing streak 4
  - By month: 2026-06 $-72, 2026-07 $-56, 2026-08 $-83, 2026-09 $-56, 2026-10 $-76, 2026-11 $-39, 2026-12 $-9
- 5 min left: 1091 trades, won 885 (81.1%); avg price 80.2c, break-even win rate 81.3%; risked $10,646, P&L $-25.79 (-0.2% of money risked)
  - Luck check: 5th pct $-281, median $-30, 95th pct $222; chance of a loss 57%
  - first half (2026-06-06 to 2026-09-10): 545 trades, win 81.3%, P&L $-6.60 (-0.1%)
  - second half (2026-09-10 to 2026-12-03): 546 trades, win 81.0%, P&L $-19.19 (-0.4%)
  - Worst drawdown $-185.29; longest losing streak 4
  - By month: 2026-06 $27, 2026-07 $54, 2026-08 $-53, 2026-09 $37, 2026-10 $-122, 2026-11 $46, 2026-12 $-14
- 8 min left: 1587 trades, won 1305 (82.2%); avg price 80.0c, break-even win rate 81.2%; risked $15,457, P&L $203.06 (+1.3% of money risked)
  - Luck check: 5th pct $-115, median $212, 95th pct $501; chance of a loss 15%
  - first half (2026-06-06 to 2026-09-05): 793 trades, win 83.4%, P&L $209.99 (+2.7%)
  - second half (2026-09-05 to 2026-12-03): 794 trades, win 81.1%, P&L $-6.93 (-0.1%)
  - Worst drawdown $-114.18; longest losing streak 3
  - By month: 2026-06 $46, 2026-07 $82, 2026-08 $91, 2026-09 $35, 2026-10 $-33, 2026-11 $14, 2026-12 $-32
- 10 min left: 1526 trades, won 1229 (80.5%); avg price 79.9c, break-even win rate 81.1%; risked $14,845, P&L $-96.58 (-0.7% of money risked)
  - Luck check: 5th pct $-396, median $-96, 95th pct $200; chance of a loss 69%
  - first half (2026-06-06 to 2026-09-03): 763 trades, win 82.0%, P&L $82.33 (+1.1%)
  - second half (2026-09-03 to 2026-12-03): 763 trades, win 79.0%, P&L $-178.91 (-2.4%)
  - Worst drawdown $-298.20; longest losing streak 5
  - By month: 2026-06 $60, 2026-07 $50, 2026-08 $-21, 2026-09 $61, 2026-10 $-172, 2026-11 $-72, 2026-12 $-3

## Strategy: never buy below 60c (buy the favorite whenever its ask is 60-95c)
- 1 min left: 1670 trades, won 1379 (82.6%); avg price 81.9c, break-even win rate 82.9%; risked $16,175, P&L $-64.18 (-0.4% of money risked)
  - Luck check: 5th pct $-382, median $-65, 95th pct $258; chance of a loss 62%
  - first half (2026-06-06 to 2026-09-14): 835 trades, win 82.0%, P&L $-41.26 (-0.5%)
  - second half (2026-09-14 to 2026-12-03): 835 trades, win 83.1%, P&L $-22.92 (-0.3%)
  - Worst drawdown $-196.42; longest losing streak 4
  - By month: 2026-06 $-74, 2026-07 $106, 2026-08 $-26, 2026-09 $-33, 2026-10 $88, 2026-11 $-111, 2026-12 $-14
- 2 min left: 3294 trades, won 2618 (79.5%); avg price 81.7c, break-even win rate 82.8%; risked $31,932, P&L $-1,292.57 (-4.0% of money risked)
  - Luck check: 5th pct $-1,785, median $-1,293, 95th pct $-835; chance of a loss 100%
  - first half (2026-06-06 to 2026-09-12): 1647 trades, win 79.9%, P&L $-595.34 (-3.7%)
  - second half (2026-09-12 to 2026-12-03): 1647 trades, win 79.1%, P&L $-697.23 (-4.4%)
  - Worst drawdown $-1,314.23; longest losing streak 5
  - By month: 2026-06 $-95, 2026-07 $-43, 2026-08 $-254, 2026-09 $-435, 2026-10 $-318, 2026-11 $-89, 2026-12 $-58
- 3 min left: 4471 trades, won 3559 (79.6%); avg price 81.5c, break-even win rate 82.5%; risked $43,363, P&L $-1,602.46 (-3.7% of money risked)
  - Luck check: 5th pct $-2,127, median $-1,597, 95th pct $-1,041; chance of a loss 100%
  - first half (2026-06-06 to 2026-09-10): 2235 trades, win 79.7%, P&L $-770.73 (-3.6%)
  - second half (2026-09-10 to 2026-12-03): 2236 trades, win 79.5%, P&L $-831.73 (-3.8%)
  - Worst drawdown $-1,655.56; longest losing streak 4
  - By month: 2026-06 $-168, 2026-07 $1, 2026-08 $-302, 2026-09 $-555, 2026-10 $-351, 2026-11 $-207, 2026-12 $-21
- 5 min left: 6391 trades, won 5124 (80.2%); avg price 80.8c, break-even win rate 81.9%; risked $62,061, P&L $-1,479.57 (-2.4% of money risked)
  - Luck check: 5th pct $-2,131, median $-1,476, 95th pct $-802; chance of a loss 100%
  - first half (2026-06-06 to 2026-09-05): 3195 trades, win 81.4%, P&L $-407.55 (-1.3%)
  - second half (2026-09-05 to 2026-12-03): 3196 trades, win 79.0%, P&L $-1,072.02 (-3.5%)
  - Worst drawdown $-1,558.80; longest losing streak 6
  - By month: 2026-06 $-27, 2026-07 $-94, 2026-08 $-193, 2026-09 $-290, 2026-10 $-364, 2026-11 $-466, 2026-12 $-47
- 8 min left: 7807 trades, won 6134 (78.6%); avg price 78.0c, break-even win rate 79.2%; risked $76,126, P&L $-735.29 (-1.0% of money risked)
  - Luck check: 5th pct $-1,502, median $-743, 95th pct $27; chance of a loss 94%
  - first half (2026-06-06 to 2026-09-04): 3903 trades, win 79.5%, P&L $7.20 (+0.0%)
  - second half (2026-09-04 to 2026-12-03): 3904 trades, win 77.7%, P&L $-742.49 (-1.9%)
  - Worst drawdown $-987.13; longest losing streak 5
  - By month: 2026-06 $-188, 2026-07 $72, 2026-08 $179, 2026-09 $99, 2026-10 $-416, 2026-11 $-347, 2026-12 $-135
- 10 min left: 7649 trades, won 5780 (75.6%); avg price 75.2c, break-even win rate 76.5%; risked $74,867, P&L $-980.37 (-1.3% of money risked)
  - Luck check: 5th pct $-1,821, median $-986, 95th pct $-169; chance of a loss 98%
  - first half (2026-06-06 to 2026-09-05): 3824 trades, win 76.2%, P&L $-123.34 (-0.3%)
  - second half (2026-09-05 to 2026-12-03): 3825 trades, win 74.9%, P&L $-857.03 (-2.3%)
  - Worst drawdown $-1,098.86; longest losing streak 6
  - By month: 2026-06 $-132, 2026-07 $-70, 2026-08 $87, 2026-09 $50, 2026-10 $-258, 2026-11 $-519, 2026-12 $-138

## Strategy: first time a side's ask hits 80-85c in the last 10 minutes (one trade per market)
- first touch: 6045 trades, won 4986 (82.5%); avg price 82.4c, break-even win rate 83.5%; risked $58,894, P&L $-697.28 (-1.2% of money risked)
  - Luck check: 5th pct $-1,248, median $-689, 95th pct $-125; chance of a loss 98%
  - first half (2026-06-06 to 2026-09-05): 3022 trades, win 83.4%, P&L $-48.20 (-0.2%)
  - second half (2026-09-05 to 2026-12-03): 3023 trades, win 81.6%, P&L $-649.08 (-2.2%)
  - Worst drawdown $-937.78; longest losing streak 5
  - By month: 2026-06 $-56, 2026-07 $202, 2026-08 $-130, 2026-09 $19, 2026-10 $-325, 2026-11 $-331, 2026-12 $-76
  - By minutes left at entry: 1m: 102 trades, win 91%, $88, 2m: 228 trades, win 80%, $-97, 3m: 317 trades, win 78%, $-223, 4m: 442 trades, win 83%, $-17, 5m: 480 trades, win 84%, $38, 6m: 608 trades, win 81%, $-184, 7m: 742 trades, win 83%, $-54, 8m: 834 trades, win 83%, $-13, 9m: 1038 trades, win 84%, $41, 10m: 1254 trades, win 82%, $-275

## Data log
```
=== Late-favorite backtest KXBTC15M, last 180 days, checkpoints [1, 2, 3, 5, 8, 10] min left ===
  series: BTC 15 min | fee quadratic x1
  /markets: 6410 markets
  /historical/markets: 27725 markets
  settled markets in window: 17055
  example market: {'ticker': 'KXBTC15M-26DEC030915-15', 'event_ticker': 'KXBTC15M-26DEC030915', 'strike_type': 'greater_or_equal', 'floor_strike': 52418.08, 'cap_strike': None, 'expiration_value': '53086.42', 'result': 'yes', 'close_time': '2026-12-03T14:15:00Z'}
  0/17055 markets, 10 minute quotes, 0 min elapsed
  1000/17055 markets, 10000 minute quotes, 9 min elapsed
  2000/17055 markets, 19990 minute quotes, 19 min elapsed
  3000/17055 markets, 29990 minute quotes, 28 min elapsed
  4000/17055 markets, 39985 minute quotes, 38 min elapsed
  5000/17055 markets, 49985 minute quotes, 47 min elapsed
  6000/17055 markets, 59985 minute quotes, 56 min elapsed
  7000/17055 markets, 69985 minute quotes, 65 min elapsed
  8000/17055 markets, 79975 minute quotes, 75 min elapsed
  9000/17055 markets, 89975 minute quotes, 84 min elapsed
  10000/17055 markets, 99968 minute quotes, 93 min elapsed
  time budget hit after 10173 markets; analysing what we have
  candle requests 10173, empty 3, minute quotes 101688
```
