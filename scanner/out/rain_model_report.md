# Rain model backtest (forecasts choose the bets)

3796 settled rain markets, 2026-07-15 to 2026-12-03, 38 cities. Test set (each month predicted by a model trained only on earlier months): 2926 markets, 2026-09-01 to 2026-12-03.
Forecast inputs: best_match_mm, best_match_wet, best_match_pop_max, best_match_pop_mean, gfs_seamless_mm, gfs_seamless_wet, ecmwf_ifs025_mm, ecmwf_ifs025_wet, icon_seamless_mm, icon_seamless_wet, gem_seamless_mm, gem_seamless_wet.

## Who predicts rain better: the model or the market price?

Brier score (lower is better) on the test set.

| When | Markets | Model | Market mid | Model + market average |
|---|---|---|---|---|
| 24h before close | 2909 | 0.0640 | 0.0556 | 0.0563 |
| 18h before close | 2875 | 0.0650 | 0.0432 | 0.0480 |
| 12h before close | 2908 | 0.0643 | 0.0324 | 0.0400 |
| 6h before close | 2885 | 0.0646 | 0.0128 | 0.0263 |

## Calibration (test set, 24h before close)

| Model chance | Markets | Actually rained | Market mid |
|---|---|---|---|
| (0.0, 0.05] | 1617 | 0% | 2c |
| (0.05, 0.15] | 357 | 12% | 17c |
| (0.15, 0.3] | 165 | 32% | 34c |
| (0.3, 0.5] | 118 | 46% | 47c |
| (0.5, 0.7] | 90 | 61% | 60c |
| (0.7, 0.85] | 88 | 69% | 70c |
| (0.85, 0.95] | 102 | 77% | 76c |
| (0.95, 1.0] | 372 | 97% | 93c |

## Trading the model vs the simple rule (test months only, $10 per bet)

| Strategy | Result | Chance it's a loser |
|---|---|---|
| Model, edge 3%+ | 1035 bets, won 58.9%, P&L $-578.94, return -5.6% | 94% |
| Model, edge 5%+ (live setting) | 951 bets, won 55.2%, P&L $-640.64, return -6.7% | 96% |
| Model, edge 8%+ | 860 bets, won 50.7%, P&L $-584.84, return -6.7% | 93% |
| Model, edge 12%+ | 763 bets, won 46.0%, P&L $-524.63, return -6.8% | 88% |
| Model, edge 20%+ | 648 bets, won 38.4%, P&L $-551.68, return -8.3% | 87% |
| Simple rule: 'no rain' 70-98c + forecast agrees | 1030 bets, won 91.6%, P&L $173.73, return +1.7% | 9% |

## Model at the live setting (5% edge): breakdowns

| Group | Result |
|---|---|
| No rain bets | 505 bets, won 61.0%, P&L $102.72, return +2.0% |
| Rain bets | 446 bets, won 48.7%, P&L $-743.36, return -16.5% |
| Price (0.0, 0.3] | 256 bets, won 14.1%, P&L $-627.15, return -23.3% |
| Price (0.3, 0.5] | 148 bets, won 41.9%, P&L $-22.10, return -1.5% |
| Price (0.5, 0.7] | 175 bets, won 58.3%, P&L $-147.50, return -8.5% |
| Price (0.7, 0.85] | 235 bets, won 83.8%, P&L $108.18, return +4.7% |
| Price (0.85, 0.97] | 137 bets, won 93.4%, P&L $47.93, return +3.6% |
| Placed 6h before close | 18 bets, won 50.0%, P&L $-59.40, return -32.2% |
| Placed 12h before close | 58 bets, won 41.4%, P&L $-104.04, return -17.5% |
| Placed 18h before close | 110 bets, won 53.6%, P&L $42.37, return +3.8% |
| Placed 24h before close | 765 bets, won 56.6%, P&L $-519.57, return -6.8% |
| 2026-09 | 346 bets, won 54.0%, P&L $-456.14, return -13.1% | 
| 2026-10 | 289 bets, won 54.3%, P&L $-187.43, return -6.5% | 
| 2026-11 | 292 bets, won 56.5%, P&L $-31.42, return -1.1% | 
| 2026-12 | 24 bets, won 66.7%, P&L $34.35, return +14.3% | 
| Bets per day | 10.1 on 94 days |

| Month | Model | Simple rule |
|---|---|---|
| 2026-09 | 346 bets, won 54.0%, P&L $-456.14, return -13.1% | 436 bets, won 93.8%, P&L $151.26, return +3.6% |
| 2026-10 | 289 bets, won 54.3%, P&L $-187.43, return -6.5% | 292 bets, won 87.0%, P&L $-91.76, return -3.2% |
| 2026-11 | 292 bets, won 56.5%, P&L $-31.42, return -1.1% | 283 bets, won 92.9%, P&L $109.22, return +4.0% |
| 2026-12 | 24 bets, won 66.7%, P&L $34.35, return +14.3% | 19 bets, won 89.5%, P&L $5.01, return +2.7% |

Read with care: test months are out-of-sample, but the data covers about one season. Fills are assumed at the quoted price; the live paper trader checks how many contracts actually sit there.
