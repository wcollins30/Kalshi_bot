# Backtest: NYC daily high (KXHIGHNY)

Run: 2026-12-04T16:38Z. Paper only.
Window: 2025-12-04 to 2026-12-03 (365 days with settled markets).
Decision time: 22:00 local standard time, 1 day(s) before the day. Forecast: models' run ~24h earlier (gfs_seamless, ecmwf_ifs025, icon_seamless, gem_seamless), bias and spread from the prior 45 days of errors.
Rules: $10 per trade, taker fee coef 0.07, buy at ask, need edge >= 0.05/contract after fee, max 2 trades per day.

## Accuracy on every bracket (lower is better)
- Brackets with a quote: 2190
- Model Brier score: 0.1133
- Market (mid price) Brier score: 0.0996
- 50/50 blend of model and market: 0.1022

## Paper trades
- Trades: 631, won 262 (42%)
- Money risked: $6,448.35; fees $265.51
- Profit after fees: $-216.35 (-3.4% of money risked)
- NO: 327 trades, won 195, P&L $-64.50 on $3,268.50
- YES: 304 trades, won 67, P&L $-151.85 on $3,179.85
- Luck check (resampling trades 3,000x): 5th pct $-1,047, median $-271, 95th pct $749; chance of a loss 68%
- Top 10 trades made $1,214.41 of the total

## By month
| Month | Trades | P&L | Risked |
|---|---|---|---|
| 2025-12 | 43 | $191.32 | $438.68 |
| 2026-01 | 55 | $299.62 | $562.38 |
| 2026-02 | 53 | $-196.54 | $544.54 |
| 2026-03 | 57 | $103.44 | $582.56 |
| 2026-04 | 59 | $-72.77 | $603.77 |
| 2026-05 | 51 | $-216.90 | $523.90 |
| 2026-06 | 51 | $82.29 | $520.71 |
| 2026-07 | 55 | $-75.28 | $559.28 |
| 2026-08 | 55 | $-88.01 | $562.01 |
| 2026-09 | 49 | $-37.15 | $498.15 |
| 2026-10 | 47 | $-91.93 | $477.93 |
| 2026-11 | 50 | $-70.73 | $511.73 |
| 2026-12 | 6 | $-43.71 | $62.71 |

## Data log
```
=== NYC (KXHIGHNY) ===
  series title: Highest temperature in NYC
  settlement sources: [{"name": "The Weather Company", "url": "https://weather.com/kalshi"}]
  fee type / multiplier: quadratic / 1
  /markets: 408 markets
  /historical/markets: 9676 markets
  settled events in window: 365 (markets 2190)
  actual highs: 415 days from ACIS station NYC
  forecast models returned: ['gfs_seamless', 'ecmwf_ifs025', 'icon_seamless', 'gem_seamless']
  forecast highs: 415 days
  sanity: station high vs Kalshi results agree 2190, disagree 0
```
