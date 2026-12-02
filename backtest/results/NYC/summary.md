# Backtest: NYC daily high (KXHIGHNY)

Run: 2026-12-02T21:17Z. Paper only.
Window: 2025-12-02 to 2026-12-01 (365 days with settled markets).
Decision time: 7:00 local standard time on the day. Forecast: models' run ~24h earlier (gfs_seamless, ecmwf_ifs025, icon_seamless, gem_seamless), bias and spread from the prior 45 days of errors.
Rules: $10 per trade, taker fee coef 0.07, buy at ask, need edge >= 0.05/contract after fee, max 2 trades per day.

## Accuracy on every bracket (lower is better)
- Brackets with a quote: 2190
- Model Brier score: 0.1134
- Market (mid price) Brier score: 0.0891
- 50/50 blend of model and market: 0.0947

## Paper trades
- Trades: 654, won 223 (34%)
- Money risked: $6,732.61; fees $304.49
- Profit after fees: $-1,597.61 (-23.7% of money risked)
- NO: 342 trades, won 175, P&L $-232.02 on $3,452.02
- YES: 312 trades, won 48, P&L $-1,365.59 on $3,280.59

## By month
| Month | Trades | P&L | Risked |
|---|---|---|---|
| 2025-12 | 49 | $-232.27 | $504.27 |
| 2026-01 | 50 | $-219.08 | $512.08 |
| 2026-02 | 51 | $-228.77 | $525.77 |
| 2026-03 | 59 | $-158.89 | $607.89 |
| 2026-04 | 59 | $-160.39 | $607.39 |
| 2026-05 | 55 | $-94.11 | $569.11 |
| 2026-06 | 53 | $-85.45 | $547.45 |
| 2026-07 | 55 | $-175.30 | $565.30 |
| 2026-08 | 59 | $77.45 | $608.55 |
| 2026-09 | 50 | $-107.42 | $514.42 |
| 2026-10 | 55 | $31.09 | $563.91 |
| 2026-11 | 57 | $-238.14 | $586.14 |
| 2026-12 | 2 | $-6.33 | $20.33 |

## Data log
```
=== NYC (KXHIGHNY) ===
  series title: Highest temperature in NYC
  settlement sources: [{"name": "The Weather Company", "url": "https://weather.com/kalshi"}]
  fee type / multiplier: quadratic / 1
  /markets: 408 markets
  /historical/markets: 9664 markets
  settled events in window: 365 (markets 2190)
  actual highs: 415 days from ACIS station NYC
  forecast models returned: ['gfs_seamless', 'ecmwf_ifs025', 'icon_seamless', 'gem_seamless']
  forecast highs: 415 days
  sanity: station high vs Kalshi results agree 2190, disagree 0
```
