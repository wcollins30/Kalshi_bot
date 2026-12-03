# BTC daily backtest (KXBTCD)

Run 2026-12-03T15:09Z. Paper only. Last 180 days, decisions at [10, 14] ET, 5 pm ET close. Buy at ask, $10 per trade, fee coef 0.07, edge >= 0.05, max 1 trades per event per decision time.

## Accuracy (lower is better)
- Market mid: 0.1287 (2994 quotes)
- Model iv: 0.1323 (2994 quotes)
- Model rv: 0.1321 (2994 quotes)

## Paper trades, model iv
- Trades 169, won 47; risked $1,742.63; fees $80.65
- Profit after fees $-681.63 (-39.1%)
- Luck check: 5th pct $-1,018, median $-688, 95th pct $-294; chance of a loss 100%
- 10:00 ET: 86 trades, P&L $-233.89
- 14:00 ET: 83 trades, P&L $-447.74
- By month: 26AUG $-306, 26DEC $2, 26JUL $-195, 26JUN $-63, 26NOV $126, 26OCT $-56, 26SEP $-190

## Paper trades, model rv
- Trades 167, won 105; risked $1,667.10; fees $48.09
- Profit after fees $-83.10 (-5.0%)
- Luck check: 5th pct $-325, median $-85, 95th pct $200; chance of a loss 70%
- 10:00 ET: 96 trades, P&L $-52.31
- 14:00 ET: 71 trades, P&L $-30.79
- By month: 26AUG $63, 26DEC $5, 26JUL $-45, 26JUN $-33, 26NOV $-29, 26OCT $-47, 26SEP $2

## Data log
```
=== BTC daily (KXBTCD), last 180 days, decisions [10, 14] ET ===
  series: Bitcoin price Above/below | fee quadratic x1 | sources [{'name': 'CF Benchmarks', 'url': 'https://www.cfbenchmarks.com/data/indices/BRTI?ref=blog.cfbenchmarks.com'}]
  event lookups with no markets: 0
  daily 5 pm events: 180, markets 13741, strike types {'greater': 13741}
  price source coinbase: 4386 hourly closes
  DVOL: 4385 hourly values
  priced quotes (mid 5-95c): 2994
```
