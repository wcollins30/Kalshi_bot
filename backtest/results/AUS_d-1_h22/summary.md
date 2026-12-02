# Backtest: AUS daily high (KXHIGHAUS)

Run: 2026-12-02T23:20Z. Paper only.
Window: 2025-12-02 to 2026-12-01 (365 days with settled markets).
Decision time: 22:00 local standard time, 1 day(s) before the day. Forecast: models' run ~24h earlier (gfs_seamless, ecmwf_ifs025, icon_seamless, gem_seamless), bias and spread from the prior 45 days of errors.
Rules: $10 per trade, taker fee coef 0.07, buy at ask, need edge >= 0.05/contract after fee, max 2 trades per day.

## Accuracy on every bracket (lower is better)
- Brackets with a quote: 2190
- Model Brier score: 0.1177
- Market (mid price) Brier score: 0.1002
- 50/50 blend of model and market: 0.1050

## Paper trades
- Trades: 669, won 216 (32%)
- Money risked: $6,867.22; fees $303.53
- Profit after fees: $-1,674.22 (-24.4% of money risked)
- NO: 345 trades, won 183, P&L $-423.47 on $3,453.47
- YES: 324 trades, won 33, P&L $-1,250.75 on $3,413.75
- Luck check (resampling trades 3,000x): 5th pct $-2,453, median $-1,697, 95th pct $-843; chance of a loss 100%
- Top 10 trades made $1,116.31 of the total

## By month
| Month | Trades | P&L | Risked |
|---|---|---|---|
| 2025-12 | 54 | $-114.06 | $550.06 |
| 2026-01 | 53 | $143.17 | $536.83 |
| 2026-02 | 51 | $-245.81 | $524.81 |
| 2026-03 | 57 | $-91.36 | $585.36 |
| 2026-04 | 51 | $172.66 | $523.34 |
| 2026-05 | 59 | $-259.58 | $609.58 |
| 2026-06 | 58 | $-57.03 | $595.03 |
| 2026-07 | 55 | $-165.16 | $565.16 |
| 2026-08 | 60 | $-281.04 | $618.04 |
| 2026-09 | 50 | $-17.71 | $507.71 |
| 2026-10 | 60 | $-358.05 | $620.05 |
| 2026-11 | 59 | $-398.36 | $610.36 |
| 2026-12 | 2 | $-1.89 | $20.89 |

## Data log
```
=== AUS (KXHIGHAUS) ===
  series title: Highest temperature in Austin
  settlement sources: [{"name": "The Weather Company", "url": "https://weather.com/kalshi"}]
  fee type / multiplier: quadratic / 1
  /markets: 408 markets
  /historical/markets: 7413 markets
  settled events in window: 365 (markets 2190)
  actual highs: 415 days from ACIS station AUS
  forecast models returned: ['gfs_seamless', 'ecmwf_ifs025', 'icon_seamless', 'gem_seamless']
  forecast highs: 415 days
  sanity: station high vs Kalshi results agree 2190, disagree 0
```
