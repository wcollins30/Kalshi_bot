# Backtest: NYC daily high (KXHIGHNY)

Run: 2026-12-02T21:42Z. Paper only.
Window: 2025-12-02 to 2026-12-01 (365 days with settled markets).
Decision time: 17:00 local standard time, 1 day(s) before the day. Forecast: models' run ~24h earlier (gfs_seamless, ecmwf_ifs025, icon_seamless, gem_seamless), bias and spread from the prior 45 days of errors.
Rules: $10 per trade, taker fee coef 0.07, buy at ask, need edge >= 0.05/contract after fee, max 2 trades per day.

## Accuracy on every bracket (lower is better)
- Brackets with a quote: 2190
- Model Brier score: 0.1134
- Market (mid price) Brier score: 0.1047
- 50/50 blend of model and market: 0.1054

## Paper trades
- Trades: 603, won 262 (43%)
- Money risked: $6,149.59; fees $247.91
- Profit after fees: $816.41 (13.3% of money risked)
- NO: 300 trades, won 191, P&L $25.38 on $2,985.62
- YES: 303 trades, won 71, P&L $791.03 on $3,163.97

## By month
| Month | Trades | P&L | Risked |
|---|---|---|---|
| 2025-12 | 50 | $494.46 | $508.54 |
| 2026-01 | 54 | $105.22 | $551.78 |
| 2026-02 | 49 | $12.99 | $504.01 |
| 2026-03 | 55 | $51.72 | $560.28 |
| 2026-04 | 54 | $39.22 | $549.78 |
| 2026-05 | 60 | $81.36 | $614.64 |
| 2026-06 | 43 | $27.38 | $439.62 |
| 2026-07 | 49 | $-35.75 | $496.75 |
| 2026-08 | 46 | $-113.77 | $468.77 |
| 2026-09 | 44 | $124.56 | $446.44 |
| 2026-10 | 45 | $-48.15 | $457.15 |
| 2026-11 | 52 | $81.82 | $531.18 |
| 2026-12 | 2 | $-4.65 | $20.65 |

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
