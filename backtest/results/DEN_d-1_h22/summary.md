# Backtest: DEN daily high (KXHIGHDEN)

Run: 2026-12-02T23:20Z. Paper only.
Window: 2025-12-02 to 2026-12-01 (365 days with settled markets).
Decision time: 22:00 local standard time, 1 day(s) before the day. Forecast: models' run ~24h earlier (gfs_seamless, ecmwf_ifs025, icon_seamless, gem_seamless), bias and spread from the prior 45 days of errors.
Rules: $10 per trade, taker fee coef 0.07, buy at ask, need edge >= 0.05/contract after fee, max 2 trades per day.

## Accuracy on every bracket (lower is better)
- Brackets with a quote: 2190
- Model Brier score: 0.1167
- Market (mid price) Brier score: 0.1073
- 50/50 blend of model and market: 0.1089

## Paper trades
- Trades: 593, won 228 (38%)
- Money risked: $6,050.72; fees $249.29
- Profit after fees: $-284.72 (-4.7% of money risked)
- NO: 315 trades, won 187, P&L $-178.50 on $3,130.50
- YES: 278 trades, won 41, P&L $-106.22 on $2,920.22
- Luck check (resampling trades 3,000x): 5th pct $-1,430, median $-342, 95th pct $995; chance of a loss 67%
- Top 10 trades made $1,770.14 of the total

## By month
| Month | Trades | P&L | Risked |
|---|---|---|---|
| 2025-12 | 37 | $565.94 | $374.06 |
| 2026-01 | 50 | $-61.40 | $506.40 |
| 2026-02 | 34 | $-207.63 | $347.63 |
| 2026-03 | 53 | $-6.58 | $540.58 |
| 2026-04 | 57 | $-282.57 | $583.57 |
| 2026-05 | 52 | $-357.86 | $530.86 |
| 2026-06 | 49 | $189.36 | $498.64 |
| 2026-07 | 54 | $42.93 | $552.07 |
| 2026-08 | 49 | $-50.53 | $494.53 |
| 2026-09 | 49 | $7.92 | $499.08 |
| 2026-10 | 52 | $-172.85 | $535.85 |
| 2026-11 | 56 | $58.90 | $577.10 |
| 2026-12 | 1 | $-10.35 | $10.35 |

## Data log
```
=== DEN (KXHIGHDEN) ===
  series title: Highest temperature in Denver
  settlement sources: [{"name": "The Weather Company", "url": "https://weather.com/kalshi"}]
  fee type / multiplier: quadratic / 1
  /markets: 408 markets
  /historical/markets: 4086 markets
  settled events in window: 365 (markets 2190)
  actual highs: 415 days from ACIS station DEN
  forecast models returned: ['gfs_seamless', 'ecmwf_ifs025', 'icon_seamless', 'gem_seamless']
  forecast highs: 415 days
  sanity: station high vs Kalshi results agree 2190, disagree 0
```
