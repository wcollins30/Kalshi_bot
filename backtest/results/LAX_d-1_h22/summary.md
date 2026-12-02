# Backtest: LAX daily high (KXHIGHLAX)

Run: 2026-12-02T22:56Z. Paper only.
Window: 2025-12-02 to 2026-12-01 (365 days with settled markets).
Decision time: 22:00 local standard time, 1 day(s) before the day. Forecast: models' run ~24h earlier (gfs_seamless, ecmwf_ifs025, icon_seamless, gem_seamless), bias and spread from the prior 45 days of errors.
Rules: $10 per trade, taker fee coef 0.07, buy at ask, need edge >= 0.05/contract after fee, max 2 trades per day.

## Accuracy on every bracket (lower is better)
- Brackets with a quote: 2190
- Model Brier score: 0.1221
- Market (mid price) Brier score: 0.0982
- 50/50 blend of model and market: 0.1040

## Paper trades
- Trades: 668, won 215 (32%)
- Money risked: $6,871.32; fees $310.78
- Profit after fees: $-1,766.32 (-25.7% of money risked)
- NO: 354 trades, won 178, P&L $-339.18 on $3,555.18
- YES: 314 trades, won 37, P&L $-1,427.14 on $3,316.14
- Luck check (resampling trades 3,000x): 5th pct $-2,395, median $-1,744, 95th pct $-1,052; chance of a loss 100%
- Top 10 trades made $855.55 of the total

## By month
| Month | Trades | P&L | Risked |
|---|---|---|---|
| 2025-12 | 52 | $-29.65 | $527.65 |
| 2026-01 | 49 | $129.95 | $497.05 |
| 2026-02 | 44 | $55.72 | $449.28 |
| 2026-03 | 59 | $-72.37 | $605.37 |
| 2026-04 | 56 | $-358.79 | $574.79 |
| 2026-05 | 60 | $-295.67 | $617.67 |
| 2026-06 | 60 | $-296.14 | $622.14 |
| 2026-07 | 56 | $-9.19 | $577.19 |
| 2026-08 | 61 | $-145.62 | $631.62 |
| 2026-09 | 57 | $-163.73 | $588.73 |
| 2026-10 | 55 | $-275.33 | $567.33 |
| 2026-11 | 57 | $-307.58 | $591.58 |
| 2026-12 | 2 | $2.08 | $20.92 |

## Data log
```
=== LAX (KXHIGHLAX) ===
  series title: Highest temperature in Los Angeles
  settlement sources: [{"name": "The Weather Company", "url": "https://weather.com/kalshi"}]
  fee type / multiplier: quadratic / 1
  /markets: 408 markets
  /historical/markets: 3810 markets
  settled events in window: 365 (markets 2190)
  actual highs: 415 days from ACIS station LAX
  forecast models returned: ['gfs_seamless', 'ecmwf_ifs025', 'icon_seamless', 'gem_seamless']
  forecast highs: 415 days
  sanity: station high vs Kalshi results agree 2188, disagree 2
```
