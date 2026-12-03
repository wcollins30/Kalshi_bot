# BTC daily backtest (KXBTCD)

Run 2026-12-03T01:32Z. Paper only. Last 180 days, decisions at [10, 14] ET, 5 pm ET close. Buy at ask, $10 per trade, fee coef 0.07, edge >= 0.05, max 1 trades per event per decision time.

## Accuracy (lower is better)
- Market mid: 0.1291 (2998 quotes)
- Model iv: 0.1327 (2998 quotes)
- Model rv: 0.1325 (2998 quotes)

## Paper trades, model iv
- Trades 171, won 49; risked $1,761.82; fees $80.89
- Profit after fees $-677.82 (-38.5%)
- Luck check: 5th pct $-1,031, median $-686, 95th pct $-269; chance of a loss 100%
- 10:00 ET: 87 trades, P&L $-232.34
- 14:00 ET: 84 trades, P&L $-445.48
- By month: 26AUG $-306, 26DEC $2, 26JUL $-195, 26JUN $-59, 26NOV $126, 26OCT $-56, 26SEP $-190

## Paper trades, model rv
- Trades 165, won 103; risked $1,647.86; fees $47.81
- Profit after fees $-87.86 (-5.3%)
- Luck check: 5th pct $-330, median $-92, 95th pct $179; chance of a loss 72%
- 10:00 ET: 95 trades, P&L $-54.92
- 14:00 ET: 70 trades, P&L $-32.94
- By month: 26AUG $63, 26JUL $-45, 26JUN $-33, 26NOV $-29, 26OCT $-47, 26SEP $2

## Data log
```
=== BTC daily (KXBTCD), last 180 days, decisions [10, 14] ET ===
  series: Bitcoin price Above/below | fee quadratic x1 | sources [{'name': 'CF Benchmarks', 'url': 'https://www.cfbenchmarks.com/data/indices/BRTI?ref=blog.cfbenchmarks.com'}]
  event lookups with no markets: 0
  daily 5 pm events: 180, markets 13741, strike types {'greater': 13741}
  price source coinbase: 4396 hourly closes
  DVOL: 4395 hourly values
  priced quotes (mid 5-95c): 2998
```
