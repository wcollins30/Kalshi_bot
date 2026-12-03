# Gas (AAA daily) trend-model backtest

Run 2026-12-03T16:14Z. Paper only. Walk-forward (no peeking). Buy at ask, $10/trade, fee 0.07, min edge 0.05.

## Accuracy (Brier, lower is better)
- Market mid: 0.0283  |  Trend model: 0.1082  (59367 quotes)

## Paper trades
- All: 6233 trades, won 377 (6%), avg price 12c, avg model edge 37.3c; risked $65,671, P&L $-44,950.10 (-68.4%)
  - Luck check: 5th pct $-47,247, median $-44,918, 95th $-42,340; chance of a loss 100%
- First half (2026-04-10 on): 3116 trades, won 227 (7%), avg price 13c, avg model edge 31.6c; risked $32,795, P&L $-20,841.62 (-63.6%)
  - Luck check: 5th pct $-22,682, median $-20,878, 95th $-18,849; chance of a loss 100%
- Second half (2026-10-20 on): 3117 trades, won 150 (5%), avg price 11c, avg model edge 42.9c; risked $32,876, P&L $-24,108.48 (-73.3%)
  - Luck check: 5th pct $-25,559, median $-24,099, 95th $-22,660; chance of a loss 100%
- National only: 638 trades, won 52 (8%), avg price 13c, avg model edge 38.0c; risked $6,717, P&L $-3,648.87 (-54.3%)
  - Luck check: 5th pct $-4,492, median $-3,661, 95th $-2,733; chance of a loss 100%
- States only: 5595 trades, won 325 (6%), avg price 12c, avg model edge 37.2c; risked $58,954, P&L $-41,301.23 (-70.1%)
  - Luck check: 5th pct $-43,399, median $-41,276, 95th $-38,979; chance of a loss 100%
- 12:00 ET: 1929 trades, won 170 (9%), avg price 15c, avg model edge 31.6c; risked $20,267, P&L $-11,587.14 (-57.2%)
  - Luck check: 5th pct $-13,055, median $-11,603, 95th $-9,997; chance of a loss 100%
- 17:00 ET: 2149 trades, won 112 (5%), avg price 12c, avg model edge 38.6c; risked $22,661, P&L $-16,575.63 (-73.1%)
  - Luck check: 5th pct $-17,761, median $-16,593, 95th $-15,394; chance of a loss 100%
- 21:00 ET: 2155 trades, won 95 (4%), avg price 11c, avg model edge 41.0c; risked $22,743, P&L $-16,787.33 (-73.8%)
  - Luck check: 5th pct $-18,181, median $-16,826, 95th $-15,275; chance of a loss 100%

## By series (P&L)
CO $205 (92), NE $42 (70), RI $-210 (70), ME $-217 (89), NV $-257 (110), AK $-270 (63), HI $-277 (74), ND $-329 (66), SD $-424 (70), MT $-494 (65), IN $-532 (97), WV $-542 (70), IL $-566 (166), NM $-573 (73), VT $-604 (66), KS $-622 (90), ID $-623 (78), OK $-659 (68), IA $-682 (76), MS $-712 (79), AR $-714 (81), MO $-722 (113), UT $-738 (81), DE $-742 (79), LA $-763 (82), NH $-781 (80), KY $-803 (78), WY $-812 (82), WI $-812 (89), AL $-832 (85), OR $-873 (123), WA $-920 (150), CT $-1,064 (114), CA $-1,094 (166), AZ $-1,143 (143), MD $-1,151 (132), MA $-1,178 (146), TN $-1,179 (164), NC $-1,204 (167), FL $-1,219 (181), MN $-1,240 (131), SC $-1,244 (134), TX $-1,351 (206), NJ $-1,367 (188), NY $-1,376 (186), OH $-1,410 (138), MI $-1,411 (140), VA $-1,503 (161), PA $-1,611 (181), GA $-1,696 (162), US $-3,649 (638)

## Log
- series 51, days of values 2907, markets with quotes 28020
- final trend coefficients (today, yesterday, day before): [0.741, -0.154, 0.069]
- typical daily move (no-change error) 2.85c; trend-model error 2.18c
- priced quotes (decision hours [12, 17, 21] ET day before, spread <= 25c): 59367

## Verdict (Dec 3, 2026)
The market already knows. Where the market's prices put the 50/50 line, compared with the AAA value that later settled it
(median miss, ~2,000 events each):

| Time (ET, day before) | Market's miss | Our trend model's typical miss |
|---|---|---|
| 9:00 | 0.46c | 2.2c |
| 12:00 | 0.35c | 2.2c |
| 17:00 | 0.18c | 2.2c |
| 21:00 | 0.16c | 2.2c |

Traders are pricing from real-time station prices (the data AAA's average is built from), so by midday the next AAA
number is close to known. A trend model on yesterday's AAA values is ~10x less precise and loses ~68% of money risked.
Any edge here needs real-time station data, not AAA history.

## Lead: favorites are underpriced (Dec 3, 2026) — gas/favorite_check.py
Buying the favorite side at the ask, day before, only when the bid-ask spread is 5c or less, $10/bet:
- 21:00 ET, 70-98c: 2,970 bets over 222 days, win 96.6% vs ~94.5% break-even, +3.0% of money risked; both halves +, national and states +.
- 17:00 ET, 90-98c: 2,765 bets, win 98.2%, +1.9%; 12:00 ET similar (+2%).
- Bootstrapped by day (bets on the same day move together): chance of a loss ~0% in nearly every cut.
Caveats: hourly-candle quotes, not the live order book (unknown depth; the real ask may be worse); state daily "above"
markets ended Nov 14 (now 5-bracket "change" markets, untested); national alone is ~2 bets/day.
Next: test the new state change markets + weekly; record live order books; then paper-trade live.
