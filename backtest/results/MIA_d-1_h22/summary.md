# Backtest: MIA daily high (KXHIGHMIA)

Run: 2026-12-02T22:56Z. Paper only.
Window: 2025-12-02 to 2026-12-01 (365 days with settled markets).
Decision time: 22:00 local standard time, 1 day(s) before the day. Forecast: models' run ~24h earlier (gfs_seamless, ecmwf_ifs025, icon_seamless, gem_seamless), bias and spread from the prior 45 days of errors.
Rules: $10 per trade, taker fee coef 0.07, buy at ask, need edge >= 0.05/contract after fee, max 2 trades per day.

## Accuracy on every bracket (lower is better)
- Brackets with a quote: 2188
- Model Brier score: 0.1065
- Market (mid price) Brier score: 0.0964
- 50/50 blend of model and market: 0.0982

## Paper trades
- Trades: 608, won 230 (38%)
- Money risked: $6,227.64; fees $261.79
- Profit after fees: $-191.64 (-3.1% of money risked)
- NO: 311 trades, won 168, P&L $-235.56 on $3,119.56
- YES: 297 trades, won 62, P&L $43.92 on $3,108.08
- Luck check (resampling trades 3,000x): 5th pct $-981, median $-201, 95th pct $661; chance of a loss 65%
- Top 10 trades made $1,061.27 of the total

## By month
| Month | Trades | P&L | Risked |
|---|---|---|---|
| 2025-12 | 49 | $-32.38 | $492.38 |
| 2026-01 | 43 | $268.35 | $433.65 |
| 2026-02 | 42 | $62.24 | $429.76 |
| 2026-03 | 54 | $-78.25 | $553.25 |
| 2026-04 | 47 | $-140.43 | $483.43 |
| 2026-05 | 49 | $-115.48 | $501.48 |
| 2026-06 | 51 | $-74.05 | $527.05 |
| 2026-07 | 53 | $-58.74 | $542.74 |
| 2026-08 | 46 | $210.72 | $472.28 |
| 2026-09 | 56 | $-183.59 | $573.59 |
| 2026-10 | 60 | $-100.11 | $620.11 |
| 2026-11 | 56 | $70.43 | $577.57 |
| 2026-12 | 2 | $-20.35 | $20.35 |

## Data log
```
=== MIA (KXHIGHMIA) ===
  series title: Highest temperature in Miami
  settlement sources: [{"name": "The Weather Company", "url": "https://weather.com/kalshi"}]
  fee type / multiplier: quadratic / 1
  /markets: 408 markets
  /historical/markets: 7432 markets
  settled events in window: 365 (markets 2188)
  actual highs: 414 days from ACIS station MIA
  forecast models returned: ['gfs_seamless', 'ecmwf_ifs025', 'icon_seamless', 'gem_seamless']
  forecast highs: 415 days
  sanity: station high vs Kalshi results agree 2180, disagree 2
```
