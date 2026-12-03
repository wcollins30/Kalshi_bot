# Late-favorite backtest: KXBTC15M

Run 2026-12-03T14:15Z. Paper only. Last 3 days. Buy at the ask (NO ask = 1 - YES bid), $10 per trade, Kalshi taker fee 0.07 x C x P x (1-P) rounded up per order. Markets analysed: 280.

## How often does the favorite win? (calibration)
Each row: every market where a side's ask was in that band at that checkpoint. Edge = win rate minus break-even (price + fee per contract). Positive edge = money.

| Min left | Price band | Trades | Win rate | Break-even | Edge | P&L per $100 risked |
|---|---|---|---|---|---|---|
| 1 | 60-69c | 9 | 44.4% | 66.0% | -21.5 pts | $-30.2 |
| 1 | 70-74c | 7 | 71.4% | 74.0% | -2.6 pts | $-3.0 |
| 1 | 75-79c | 8 | 100.0% | 79.1% | +20.9 pts | $+26.5 |
| 1 | 80-84c | 7 | 100.0% | 83.1% | +16.9 pts | $+20.4 |
| 1 | 85-89c | 7 | 85.7% | 87.3% | -1.6 pts | $-1.8 |
| 1 | 90-94c | 14 | 92.9% | 92.9% | -0.1 pts | $+0.4 |
| 1 | 95-98c | 36 | 97.2% | 97.7% | -0.5 pts | $-0.5 |
| 2 | 60-69c | 17 | 64.7% | 66.4% | -1.7 pts | $-3.1 |
| 2 | 70-74c | 10 | 70.0% | 73.4% | -3.4 pts | $-5.4 |
| 2 | 75-79c | 10 | 80.0% | 79.1% | +0.9 pts | $+1.6 |
| 2 | 80-84c | 11 | 81.8% | 83.8% | -1.9 pts | $-0.9 |
| 2 | 85-89c | 16 | 68.8% | 88.3% | -19.5 pts | $-22.1 |
| 2 | 90-94c | 30 | 90.0% | 93.0% | -3.0 pts | $-3.2 |
| 2 | 95-98c | 54 | 96.3% | 97.4% | -1.1 pts | $-1.1 |
| 3 | 60-69c | 26 | 57.7% | 66.2% | -8.5 pts | $-13.9 |
| 3 | 70-74c | 12 | 66.7% | 73.1% | -6.5 pts | $-9.1 |
| 3 | 75-79c | 17 | 94.1% | 78.1% | +16.0 pts | $+20.8 |
| 3 | 80-84c | 14 | 85.7% | 82.9% | +2.8 pts | $+3.3 |
| 3 | 85-89c | 14 | 85.7% | 87.8% | -2.1 pts | $-2.4 |
| 3 | 90-94c | 41 | 90.2% | 92.6% | -2.3 pts | $-2.4 |
| 3 | 95-98c | 59 | 96.6% | 97.7% | -1.1 pts | $-1.1 |
| 5 | 60-69c | 41 | 68.3% | 66.5% | +1.8 pts | $+2.4 |
| 5 | 70-74c | 14 | 50.0% | 73.0% | -23.0 pts | $-30.4 |
| 5 | 75-79c | 29 | 82.8% | 78.6% | +4.2 pts | $+5.3 |
| 5 | 80-84c | 27 | 63.0% | 83.0% | -20.0 pts | $-24.7 |
| 5 | 85-89c | 23 | 73.9% | 87.6% | -13.7 pts | $-15.7 |
| 5 | 90-94c | 41 | 85.4% | 92.6% | -7.2 pts | $-8.2 |
| 5 | 95-98c | 60 | 100.0% | 97.6% | +2.4 pts | $+2.4 |
| 8 | 60-69c | 66 | 53.0% | 66.1% | -13.1 pts | $-19.3 |
| 8 | 70-74c | 38 | 60.5% | 73.8% | -13.2 pts | $-17.5 |
| 8 | 75-79c | 18 | 83.3% | 78.0% | +5.3 pts | $+7.0 |
| 8 | 80-84c | 20 | 65.0% | 83.4% | -18.4 pts | $-21.9 |
| 8 | 85-89c | 29 | 89.7% | 88.0% | +1.7 pts | $+1.9 |
| 8 | 90-94c | 26 | 96.2% | 92.2% | +3.9 pts | $+4.5 |
| 8 | 95-98c | 35 | 97.1% | 96.7% | +0.4 pts | $+0.5 |
| 10 | 60-69c | 62 | 51.6% | 66.0% | -14.4 pts | $-21.4 |
| 10 | 70-74c | 29 | 58.6% | 73.3% | -14.7 pts | $-20.2 |
| 10 | 75-79c | 28 | 75.0% | 78.0% | -3.0 pts | $-4.4 |
| 10 | 80-84c | 36 | 77.8% | 83.2% | -5.5 pts | $-6.7 |
| 10 | 85-89c | 19 | 89.5% | 88.2% | +1.2 pts | $+1.4 |
| 10 | 90-94c | 26 | 96.2% | 92.4% | +3.8 pts | $+3.9 |
| 10 | 95-98c | 6 | 100.0% | 97.2% | +2.8 pts | $+2.9 |

## Strategy: buy whenever a side is at ~80c (77-83c ask)
- 1 min left: 14 trades, won 14 (100.0%); avg price 80.1c, break-even win rate 81.2%; risked $136, P&L $31.57 (+23.1% of money risked)
  - Luck check: 5th pct $30, median $32, 95th pct $33; chance of a loss 0%
  - first half (2026-11-30 to 2026-12-01): 7 trades, win 100.0%, P&L $15.03 (+21.8%)
  - second half (2026-12-01 to 2026-12-03): 7 trades, win 100.0%, P&L $16.54 (+24.5%)
  - Worst drawdown $0.00; longest losing streak 0
  - By month: 2026-11 $4, 2026-12 $27
- 2 min left: 16 trades, won 14 (87.5%); avg price 80.4c, break-even win rate 81.5%; risked $156, P&L $11.54 (+7.4% of money risked)
  - Luck check: 5th pct $-12, median $12, 95th pct $35; chance of a loss 24%
  - first half (2026-11-30 to 2026-12-01): 8 trades, win 100.0%, P&L $16.85 (+21.3%)
  - second half (2026-12-01 to 2026-12-03): 8 trades, win 75.0%, P&L $-5.31 (-6.9%)
  - Worst drawdown $-14.48; longest losing streak 1
  - By month: 2026-11 $4, 2026-12 $8
- 3 min left: 23 trades, won 20 (87.0%); avg price 80.0c, break-even win rate 81.1%; risked $224, P&L $16.16 (+7.2% of money risked)
  - Luck check: 5th pct $-20, median $16, 95th pct $42; chance of a loss 17%
  - first half (2026-11-30 to 2026-12-01): 11 trades, win 72.7%, P&L $-11.68 (-10.8%)
  - second half (2026-12-01 to 2026-12-03): 12 trades, win 100.0%, P&L $27.84 (+24.0%)
  - Worst drawdown $-29.56; longest losing streak 3
  - By month: 2026-11 $7, 2026-12 $9
- 5 min left: 42 trades, won 29 (69.0%); avg price 80.0c, break-even win rate 81.2%; risked $409, P&L $-61.17 (-14.9% of money risked)
  - Luck check: 5th pct $-122, median $-61, 95th pct $-1; chance of a loss 96%
  - first half (2026-11-30 to 2026-12-02): 21 trades, win 76.2%, P&L $-12.35 (-6.0%)
  - second half (2026-12-02 to 2026-12-03): 21 trades, win 61.9%, P&L $-48.82 (-23.8%)
  - Worst drawdown $-65.70; longest losing streak 2
  - By month: 2026-11 $-17, 2026-12 $-44
- 8 min left: 26 trades, won 19 (73.1%); avg price 80.0c, break-even win rate 81.1%; risked $253, P&L $-25.15 (-9.9% of money risked)
  - Luck check: 5th pct $-73, median $-25, 95th pct $20; chance of a loss 85%
  - first half (2026-11-30 to 2026-12-02): 13 trades, win 61.5%, P&L $-30.12 (-23.9%)
  - second half (2026-12-02 to 2026-12-03): 13 trades, win 84.6%, P&L $4.97 (+3.9%)
  - Worst drawdown $-39.42; longest losing streak 1
  - By month: 2026-11 $-5, 2026-12 $-20
- 10 min left: 43 trades, won 34 (79.1%); avg price 80.3c, break-even win rate 81.4%; risked $420, P&L $-12.21 (-2.9% of money risked)
  - Luck check: 5th pct $-63, median $-12, 95th pct $37; chance of a loss 63%
  - first half (2026-11-30 to 2026-12-02): 21 trades, win 66.7%, P&L $-36.59 (-17.9%)
  - second half (2026-12-02 to 2026-12-03): 22 trades, win 90.9%, P&L $24.38 (+11.3%)
  - Worst drawdown $-45.98; longest losing streak 2
  - By month: 2026-11 $-24, 2026-12 $12

## Strategy: first time a side's ask hits 80-85c in the last 10 minutes (one trade per market)
- first touch: 165 trades, won 125 (75.8%); avg price 82.3c, break-even win rate 83.3%; risked $1,610, P&L $-147.72 (-9.2% of money risked)
  - Luck check: 5th pct $-262, median $-143, 95th pct $-40; chance of a loss 99%
  - first half (2026-11-30 to 2026-12-02): 82 trades, win 72.0%, P&L $-111.52 (-13.9%)
  - second half (2026-12-02 to 2026-12-03): 83 trades, win 79.5%, P&L $-36.20 (-4.5%)
  - Worst drawdown $-174.55; longest losing streak 4
  - By month: 2026-11 $-15, 2026-12 $-133
  - By minutes left at entry: 1m: 5 trades, win 80%, $-2, 2m: 5 trades, win 100%, $10, 3m: 6 trades, win 83%, $-0, 4m: 14 trades, win 93%, $16, 5m: 20 trades, win 65%, $-44, 6m: 13 trades, win 77%, $-8, 7m: 19 trades, win 68%, $-33, 8m: 18 trades, win 67%, $-36, 9m: 27 trades, win 74%, $-29, 10m: 38 trades, win 79%, $-21

## Data log
```
=== Late-favorite backtest KXBTC15M, last 3 days, checkpoints [1, 2, 3, 5, 8, 10] min left ===
  series: BTC 15 min | fee quadratic x1
  /markets: 280 markets
  /historical/markets: 27725 markets
  settled markets in window: 280
  example market: {'ticker': 'KXBTC15M-26DEC030900-00', 'event_ticker': 'KXBTC15M-26DEC030900', 'strike_type': 'greater_or_equal', 'floor_strike': 51865.5, 'cap_strike': None, 'expiration_value': '52418.08', 'result': 'yes', 'close_time': '2026-12-03T14:00:00Z'}
  0/280 markets, 10 minute quotes, 0 min elapsed
  candle requests 280, empty 0, minute quotes 2800
```
