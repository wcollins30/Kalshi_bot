# Backtest: NYC daily high (KXHIGHNY)

Run: 2026-12-04T15:25Z. Paper only.
Window: 2025-12-04 to 2026-12-03 (365 days with settled markets).
Decision time: 17:00 local standard time, 1 day(s) before the day. Forecast: models' run ~48h earlier (gfs_seamless, ecmwf_ifs025, icon_seamless, gem_seamless), bias and spread from the prior 45 days of errors.
Rules: $10 per trade, taker fee coef 0.07, buy at ask, need edge >= 0.05/contract after fee, max 2 trades per day.

## Accuracy on every bracket (lower is better)
- Brackets with a quote: 2190
- Model Brier score: 0.1214
- Market (mid price) Brier score: 0.1044
- 50/50 blend of model and market: 0.1088

## Paper trades
- Trades: 639, won 230 (36%)
- Money risked: $6,550.03; fees $282.64
- Profit after fees: $-639.03 (-9.8% of money risked)
- NO: 330 trades, won 184, P&L $-180.14 on $3,299.14
- YES: 309 trades, won 46, P&L $-458.89 on $3,250.89
- Luck check (resampling trades 3,000x): 5th pct $-1,494, median $-653, 95th pct $295; chance of a loss 87%
- Top 10 trades made $1,352.20 of the total

## By month
| Month | Trades | P&L | Risked |
|---|---|---|---|
| 2025-12 | 42 | $-83.56 | $430.56 |
| 2026-01 | 52 | $-78.42 | $533.42 |
| 2026-02 | 53 | $-359.08 | $543.08 |
| 2026-03 | 54 | $167.03 | $552.97 |
| 2026-04 | 59 | $36.35 | $603.65 |
| 2026-05 | 60 | $-10.18 | $617.18 |
| 2026-06 | 46 | $-155.60 | $473.60 |
| 2026-07 | 55 | $34.76 | $557.24 |
| 2026-08 | 51 | $-199.91 | $521.91 |
| 2026-09 | 54 | $-24.39 | $553.39 |
| 2026-10 | 53 | $-31.58 | $545.58 |
| 2026-11 | 54 | $111.74 | $555.26 |
| 2026-12 | 6 | $-46.19 | $62.19 |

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
