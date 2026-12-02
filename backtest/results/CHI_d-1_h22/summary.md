# Backtest: CHI daily high (KXHIGHCHI)

Run: 2026-12-02T22:56Z. Paper only.
Window: 2025-12-02 to 2026-12-01 (365 days with settled markets).
Decision time: 22:00 local standard time, 1 day(s) before the day. Forecast: models' run ~24h earlier (gfs_seamless, ecmwf_ifs025, icon_seamless, gem_seamless), bias and spread from the prior 45 days of errors.
Rules: $10 per trade, taker fee coef 0.07, buy at ask, need edge >= 0.05/contract after fee, max 2 trades per day.

## Accuracy on every bracket (lower is better)
- Brackets with a quote: 2190
- Model Brier score: 0.1190
- Market (mid price) Brier score: 0.1086
- 50/50 blend of model and market: 0.1105

## Paper trades
- Trades: 605, won 267 (44%)
- Money risked: $6,165.79; fees $245.98
- Profit after fees: $496.21 (8.0% of money risked)
- NO: 311 trades, won 205, P&L $-50.32 on $3,084.32
- YES: 294 trades, won 62, P&L $546.53 on $3,081.47
- Luck check (resampling trades 3,000x): 5th pct $-417, median $453, 95th pct $1,413; chance of a loss 21%
- Top 10 trades made $1,267.19 of the total

## By month
| Month | Trades | P&L | Risked |
|---|---|---|---|
| 2025-12 | 49 | $283.87 | $493.13 |
| 2026-01 | 51 | $-20.36 | $515.36 |
| 2026-02 | 49 | $150.33 | $494.67 |
| 2026-03 | 45 | $216.63 | $459.37 |
| 2026-04 | 52 | $-83.02 | $528.02 |
| 2026-05 | 53 | $-59.87 | $540.87 |
| 2026-06 | 50 | $435.40 | $510.60 |
| 2026-07 | 48 | $-146.02 | $489.02 |
| 2026-08 | 51 | $-101.01 | $522.01 |
| 2026-09 | 49 | $-116.27 | $498.27 |
| 2026-10 | 54 | $-116.06 | $556.06 |
| 2026-11 | 52 | $72.79 | $538.21 |
| 2026-12 | 2 | $-20.20 | $20.20 |

## Data log
```
=== CHI (KXHIGHCHI) ===
  series title: Highest temperature in Chicago
  settlement sources: [{"name": "The Weather Company", "url": "https://weather.com/kalshi"}]
  fee type / multiplier: quadratic / 1
  /markets: 408 markets
  /historical/markets: 9661 markets
  settled events in window: 365 (markets 2190)
  actual highs: 415 days from ACIS station MDW
  forecast models returned: ['gfs_seamless', 'ecmwf_ifs025', 'icon_seamless', 'gem_seamless']
  forecast highs: 415 days
  sanity: station high vs Kalshi results agree 2190, disagree 0
```
