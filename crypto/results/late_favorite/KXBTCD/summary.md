# Late-favorite backtest: KXBTCD

Run 2026-12-03T14:23Z. Paper only. Last 3 days. Buy at the ask (NO ask = 1 - YES bid), $10 per trade, Kalshi taker fee 0.07 x C x P x (1-P) rounded up per order. Markets analysed: 784.

## How often does the favorite win? (calibration)
Each row: every market where a side's ask was in that band at that checkpoint. Edge = win rate minus break-even (price + fee per contract). Positive edge = money.

| Min left | Price band | Trades | Win rate | Break-even | Edge | P&L per $100 risked |
|---|---|---|---|---|---|---|
| 2 | 60-69c | 21 | 61.9% | 66.7% | -4.8 pts | $-6.3 |
| 2 | 70-74c | 3 | 100.0% | 73.8% | +26.2 pts | $+35.7 |
| 2 | 75-79c | 7 | 85.7% | 77.6% | +8.1 pts | $+9.9 |
| 2 | 80-84c | 11 | 90.9% | 83.4% | +7.5 pts | $+9.0 |
| 2 | 85-89c | 17 | 94.1% | 87.8% | +6.3 pts | $+7.2 |
| 2 | 90-94c | 19 | 94.7% | 93.0% | +1.7 pts | $+1.9 |
| 2 | 95-98c | 46 | 95.7% | 97.3% | -1.6 pts | $-1.7 |
| 5 | 60-69c | 23 | 82.6% | 66.1% | +16.5 pts | $+25.1 |
| 5 | 70-74c | 17 | 70.6% | 73.5% | -2.9 pts | $-4.5 |
| 5 | 75-79c | 18 | 66.7% | 78.4% | -11.8 pts | $-14.7 |
| 5 | 80-84c | 25 | 84.0% | 83.3% | +0.7 pts | $+0.9 |
| 5 | 85-89c | 25 | 84.0% | 88.3% | -4.3 pts | $-4.8 |
| 5 | 90-94c | 37 | 94.6% | 92.6% | +2.0 pts | $+2.3 |
| 5 | 95-98c | 76 | 98.7% | 97.2% | +1.5 pts | $+1.5 |
| 10 | 60-69c | 45 | 68.9% | 66.6% | +2.3 pts | $+3.3 |
| 10 | 70-74c | 27 | 63.0% | 73.6% | -10.7 pts | $-14.1 |
| 10 | 75-79c | 30 | 70.0% | 78.4% | -8.4 pts | $-10.3 |
| 10 | 80-84c | 32 | 90.6% | 83.2% | +7.4 pts | $+9.0 |
| 10 | 85-89c | 24 | 95.8% | 88.4% | +7.4 pts | $+8.4 |
| 10 | 90-94c | 52 | 94.2% | 92.9% | +1.4 pts | $+1.2 |
| 10 | 95-98c | 101 | 94.1% | 97.0% | -2.9 pts | $-3.0 |
| 15 | 60-69c | 49 | 73.5% | 66.0% | +7.5 pts | $+12.0 |
| 15 | 70-74c | 26 | 57.7% | 73.4% | -15.7 pts | $-21.3 |
| 15 | 75-79c | 29 | 82.8% | 78.2% | +4.5 pts | $+5.3 |
| 15 | 80-84c | 32 | 75.0% | 83.2% | -8.2 pts | $-10.0 |
| 15 | 85-89c | 45 | 84.4% | 87.8% | -3.4 pts | $-3.8 |
| 15 | 90-94c | 73 | 87.7% | 92.6% | -4.9 pts | $-5.4 |
| 15 | 95-98c | 119 | 96.6% | 97.1% | -0.5 pts | $-0.5 |
| 20 | 60-69c | 56 | 60.7% | 66.3% | -5.6 pts | $-8.2 |
| 20 | 70-74c | 28 | 57.1% | 73.3% | -16.1 pts | $-22.3 |
| 20 | 75-79c | 38 | 89.5% | 78.6% | +10.9 pts | $+13.7 |
| 20 | 80-84c | 35 | 85.7% | 83.2% | +2.6 pts | $+3.0 |
| 20 | 85-89c | 56 | 82.1% | 87.8% | -5.7 pts | $-6.4 |
| 20 | 90-94c | 76 | 89.5% | 92.7% | -3.2 pts | $-3.3 |
| 20 | 95-98c | 144 | 93.8% | 97.1% | -3.3 pts | $-3.4 |
| 30 | 60-69c | 69 | 60.9% | 66.0% | -5.1 pts | $-8.7 |
| 30 | 70-74c | 38 | 73.7% | 73.3% | +0.4 pts | $+0.5 |
| 30 | 75-79c | 42 | 71.4% | 78.3% | -6.8 pts | $-8.6 |
| 30 | 80-84c | 54 | 72.2% | 83.0% | -10.8 pts | $-13.1 |
| 30 | 85-89c | 61 | 88.5% | 88.2% | +0.3 pts | $+0.3 |
| 30 | 90-94c | 97 | 87.6% | 92.9% | -5.2 pts | $-5.6 |
| 30 | 95-98c | 166 | 97.0% | 97.1% | -0.1 pts | $-0.2 |

## Strategy: buy whenever a side is at ~80c (77-83c ask)
- 2 min left: 14 trades, won 13 (92.9%); avg price 81.3c, break-even win rate 82.4%; risked $138, P&L $17.62 (+12.7% of money risked)
  - Luck check: 5th pct $-6, median $18, 95th pct $30; chance of a loss 6%
  - first half (2026-11-30 to 2026-12-01): 7 trades, win 100.0%, P&L $13.78 (+19.6%)
  - second half (2026-12-01 to 2026-12-03): 7 trades, win 85.7%, P&L $3.84 (+5.6%)
  - Worst drawdown $-9.74; longest losing streak 1
  - By month: 2026-11 $8, 2026-12 $10
- 5 min left: 31 trades, won 24 (77.4%); avg price 80.5c, break-even win rate 81.7%; risked $304, P&L $-15.80 (-5.2% of money risked)
  - Luck check: 5th pct $-63, median $-15, 95th pct $31; chance of a loss 71%
  - first half (2026-11-30 to 2026-12-02): 15 trades, win 80.0%, P&L $-2.17 (-1.5%)
  - second half (2026-12-02 to 2026-12-03): 16 trades, win 75.0%, P&L $-13.63 (-8.6%)
  - Worst drawdown $-29.38; longest losing streak 2
  - By month: 2026-11 $-0, 2026-12 $-16
- 10 min left: 43 trades, won 34 (79.1%); avg price 80.0c, break-even win rate 81.1%; risked $418, P&L $-10.46 (-2.5% of money risked)
  - Luck check: 5th pct $-59, median $-9, 95th pct $39; chance of a loss 55%
  - first half (2026-11-30 to 2026-12-02): 21 trades, win 85.7%, P&L $12.44 (+6.1%)
  - second half (2026-12-02 to 2026-12-03): 22 trades, win 72.7%, P&L $-22.90 (-10.7%)
  - Worst drawdown $-30.15; longest losing streak 2
  - By month: 2026-11 $0, 2026-12 $-11
- 15 min left: 41 trades, won 33 (80.5%); avg price 80.2c, break-even win rate 81.4%; risked $400, P&L $-4.39 (-1.1% of money risked)
  - Luck check: 5th pct $-55, median $-4, 95th pct $45; chance of a loss 57%
  - first half (2026-11-30 to 2026-12-02): 20 trades, win 85.0%, P&L $8.44 (+4.3%)
  - second half (2026-12-02 to 2026-12-03): 21 trades, win 76.2%, P&L $-12.83 (-6.3%)
  - Worst drawdown $-25.61; longest losing streak 2
  - By month: 2026-11 $-15, 2026-12 $11
- 20 min left: 51 trades, won 45 (88.2%); avg price 79.7c, break-even win rate 80.9%; risked $495, P&L $45.09 (+9.1% of money risked)
  - Luck check: 5th pct $-4, median $45, 95th pct $92; chance of a loss 8%
  - first half (2026-11-30 to 2026-12-01): 25 trades, win 96.0%, P&L $45.59 (+18.8%)
  - second half (2026-12-02 to 2026-12-03): 26 trades, win 80.8%, P&L $-0.50 (-0.2%)
  - Worst drawdown $-19.47; longest losing streak 2
  - By month: 2026-11 $21, 2026-12 $24
- 30 min left: 71 trades, won 50 (70.4%); avg price 80.2c, break-even win rate 81.4%; risked $693, P&L $-93.29 (-13.5% of money risked)
  - Luck check: 5th pct $-172, median $-93, 95th pct $-21; chance of a loss 98%
  - first half (2026-11-30 to 2026-12-01): 35 trades, win 80.0%, P&L $-4.10 (-1.2%)
  - second half (2026-12-01 to 2026-12-03): 36 trades, win 61.1%, P&L $-89.19 (-25.3%)
  - Worst drawdown $-111.73; longest losing streak 5
  - By month: 2026-11 $-8, 2026-12 $-85

## Strategy: first time a side's ask hits 80-85c in the last 30 minutes (one trade per market)
- first touch: 352 trades, won 270 (76.7%); avg price 82.5c, break-even win rate 83.5%; risked $3,428, P&L $-284.41 (-8.3% of money risked)
  - Luck check: 5th pct $-445, median $-284, 95th pct $-134; chance of a loss 100%
  - first half (2026-11-30 to 2026-12-01): 176 trades, win 77.3%, P&L $-130.09 (-7.6%)
  - second half (2026-12-01 to 2026-12-03): 176 trades, win 76.1%, P&L $-154.32 (-9.0%)
  - Worst drawdown $-304.86; longest losing streak 6
  - By month: 2026-11 $-32, 2026-12 $-252
  - By minutes left at entry: 1m: 1 trades, win 0%, $-10, 2m: 2 trades, win 100%, $4, 3m: 2 trades, win 50%, $-8, 4m: 3 trades, win 100%, $6, 5m: 4 trades, win 100%, $7, 6m: 8 trades, win 88%, $3, 7m: 6 trades, win 83%, $-1, 8m: 2 trades, win 50%, $-8, 9m: 10 trades, win 60%, $-27, 10m: 4 trades, win 75%, $-3, 11m: 4 trades, win 100%, $7, 12m: 6 trades, win 100%, $12, 13m: 5 trades, win 60%, $-14, 14m: 9 trades, win 100%, $17, 15m: 1 trades, win 0%, $-10, 16m: 7 trades, win 86%, $2, 17m: 13 trades, win 77%, $-10, 18m: 5 trades, win 60%, $-14, 19m: 11 trades, win 73%, $-13, 20m: 9 trades, win 100%, $18, 21m: 9 trades, win 78%, $-7, 22m: 20 trades, win 75%, $-22, 23m: 13 trades, win 85%, $2, 24m: 16 trades, win 69%, $-26, 25m: 12 trades, win 75%, $-12, 26m: 18 trades, win 83%, $-1, 27m: 22 trades, win 68%, $-41, 28m: 25 trades, win 76%, $-23, 29m: 43 trades, win 79%, $-21, 30m: 62 trades, win 71%, $-90

## Data log
```
=== Late-favorite backtest KXBTCD, last 3 days, checkpoints [2, 5, 10, 15, 20, 30] min left ===
  series: Bitcoin price Above/below | fee quadratic x1
  /markets: 12500 markets
  /historical/markets: 1421397 markets
  settled markets in window: 12500
  example market: {'ticker': 'KXBTCD-26DEC0309-T68799.99', 'event_ticker': 'KXBTCD-26DEC0309', 'strike_type': 'greater', 'floor_strike': 68799.99, 'cap_strike': None, 'expiration_value': '52418.08', 'result': 'no', 'close_time': '2026-12-03T14:00:00Z'}
  strikes within 1.0% of final price: 784 (coinbase used as reference 0x)
  by close hour ET: {'00': 35, '01': 35, '02': 24, '03': 24, '04': 24, '05': 24, '06': 35, '07': 35, '08': 34, '09': 35, '10': 35, '11': 36, '12': 36, '13': 36, '14': 37, '15': 36, '16': 35, '17': 14, '18': 35, '19': 36, '20': 35, '21': 36, '22': 36, '23': 36}
  0/784 markets, 30 minute quotes, 6 min elapsed
  candle requests 784, empty 0, minute quotes 23519
```
