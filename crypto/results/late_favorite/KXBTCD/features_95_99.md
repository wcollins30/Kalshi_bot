# What separates winning 95-99c bets? (KXBTCD)

One bet per market: first minute in the last 30 minutes a side's ask is 95-99c. $10 per bet, taker fee. Train = oldest 2/3, test = newest 1/3 (never used to pick anything).

- All bets, train: 6226 bets, win 96.7% (±0.4%), break-even ~97.2%, $-357 (-0.6%)
- All bets, test: 3114 bets, win 96.9% (±0.6%), break-even ~97.0%, $-60 (-0.2%)

## One feature at a time (cutoffs set on train)
A feature is only interesting if the same bucket is good in BOTH train and test.

### mins_left
- <= 20: train 2077 bets, win 95.9% (±0.9%), break-even ~96.6%, $-149 (-0.7%) | test 1231 bets, win 96.6% (±1.0%), break-even ~96.6%, $-2 (-0.0%)
- 20 to 30: train 4149 bets, win 97.0% (±0.5%), break-even ~97.5%, $-208 (-0.5%) | test 1883 bets, win 97.0% (±0.8%), break-even ~97.3%, $-58 (-0.3%)
- > 30: train 0 bets | test 0 bets

### spread
- <= 0.01: train 5888 bets, win 96.8% (±0.4%), break-even ~97.2%, $-254 (-0.4%) | test 3052 bets, win 97.0% (±0.6%), break-even ~97.0%, $-19 (-0.1%)
- 0.01 to 0.01: train 0 bets | test 0 bets
- > 0.01: train 338 bets, win 94.1% (±2.5%), break-even ~97.1%, $-103 (-3.1%) | test 62 bets, win 90.3% (±7.4%), break-even ~97.0%, $-41 (-6.8%)

### mom3
- <= 0.04: train 1060 bets, win 96.1% (±1.2%), break-even ~96.9%, $-81 (-0.8%) | test 487 bets, win 95.1% (±1.9%), break-even ~96.8%, $-83 (-1.8%)
- 0.04 to 0.11: train 1058 bets, win 96.1% (±1.2%), break-even ~96.2%, $-3 (-0.0%) | test 609 bets, win 96.6% (±1.4%), break-even ~96.2%, $22 (+0.4%)
- > 0.11: train 929 bets, win 95.5% (±1.3%), break-even ~96.8%, $-125 (-1.4%) | test 600 bets, win 97.5% (±1.2%), break-even ~96.8%, $42 (+0.7%)

### vol30
- <= 3.407: train 2078 bets, win 96.8% (±0.8%), break-even ~97.3%, $-92 (-0.5%) | test 257 bets, win 96.9% (±2.1%), break-even ~97.1%, $-6 (-0.2%)
- 3.407 to 5.069: train 2073 bets, win 97.3% (±0.7%), break-even ~97.3%, $9 (+0.0%) | test 757 bets, win 97.9% (±1.0%), break-even ~97.2%, $52 (+0.7%)
- > 5.069: train 2075 bets, win 95.8% (±0.9%), break-even ~97.1%, $-274 (-1.4%) | test 2100 bets, win 96.5% (±0.8%), break-even ~97.0%, $-107 (-0.5%)

### btc_ret5
- <= -0.38: train 2076 bets, win 96.3% (±0.8%), break-even ~97.8%, $-323 (-1.6%) | test 999 bets, win 95.7% (±1.3%), break-even ~97.6%, $-187 (-1.9%)
- -0.38 to 6.44: train 2077 bets, win 97.4% (±0.7%), break-even ~97.1%, $68 (+0.3%) | test 707 bets, win 96.9% (±1.3%), break-even ~97.0%, $-10 (-0.2%)
- > 6.44: train 2073 bets, win 96.3% (±0.8%), break-even ~96.8%, $-102 (-0.5%) | test 1408 bets, win 97.7% (±0.8%), break-even ~96.7%, $138 (+1.0%)

### z
- <= 1.598: train 2078 bets, win 95.7% (±0.9%), break-even ~96.3%, $-114 (-0.6%) | test 1222 bets, win 96.6% (±1.0%), break-even ~96.3%, $36 (+0.3%)
- 1.598 to 2.147: train 2074 bets, win 96.3% (±0.8%), break-even ~97.0%, $-141 (-0.7%) | test 1134 bets, win 96.6% (±1.1%), break-even ~97.0%, $-45 (-0.4%)
- > 2.147: train 2074 bets, win 97.9% (±0.6%), break-even ~98.4%, $-102 (-0.5%) | test 758 bets, win 97.8% (±1.1%), break-even ~98.4%, $-51 (-0.7%)

### edge_model
- <= -0.0186: train 2079 bets, win 96.2% (±0.8%), break-even ~96.6%, $-99 (-0.5%) | test 1199 bets, win 96.7% (±1.0%), break-even ~96.6%, $19 (+0.2%)
- -0.0186 to 0.0072: train 2085 bets, win 96.4% (±0.8%), break-even ~97.6%, $-263 (-1.3%) | test 1109 bets, win 97.4% (±0.9%), break-even ~97.4%, $-5 (-0.1%)
- > 0.0072: train 2062 bets, win 97.5% (±0.7%), break-even ~97.5%, $5 (+0.0%) | test 806 bets, win 96.3% (±1.3%), break-even ~97.2%, $-74 (-0.9%)

### us_hours
- = 0: train 3766 bets, win 97.1% (±0.5%), break-even ~97.3%, $-57 (-0.2%) | test 2001 bets, win 97.3% (±0.7%), break-even ~97.1%, $44 (+0.2%)
- = 1: train 2460 bets, win 95.9% (±0.8%), break-even ~97.2%, $-300 (-1.3%) | test 1113 bets, win 96.0% (±1.1%), break-even ~97.0%, $-104 (-1.0%)

### is_yes
- = 0: train 3136 bets, win 96.7% (±0.6%), break-even ~97.2%, $-180 (-0.6%) | test 1554 bets, win 97.3% (±0.8%), break-even ~97.0%, $40 (+0.3%)
- = 1: train 3090 bets, win 96.7% (±0.6%), break-even ~97.2%, $-177 (-0.6%) | test 1560 bets, win 96.4% (±0.9%), break-even ~97.1%, $-100 (-0.7%)

## Combined model (logistic regression, fit on train only)
Weights (+ = more likely to win): mins_left +0.03, spread -0.11, vol30 -0.08, btc_ret5 +0.06, z +0.04, us_hours -0.07, is_yes +0.01, price +0.19

- Bet only when model says win chance > price + fee + 0.00: train 3 bets, win 100.0% (±0.0%), break-even ~95.4%, $1 (+4.8%) | **test 0 bets**
- Bet only when model says win chance > price + fee + 0.01: train 0 bets | **test 0 bets**
- Bet only when model says win chance > price + fee + 0.01: train 0 bets | **test 0 bets**
- Bet only when model says win chance > price + fee + 0.02: train 0 bets | **test 0 bets**


## Data log
```
=== Feature analysis KXBTCD: 13771 markets with quotes ===
  /markets: 290636 markets
  /historical/markets: 1421397 markets
  strikes found for 13771 markets
  coinbase 1-minute prices: 130986
  bets (first touch 95-99c in last 30 min): 9340; train 6226 to 2026-11-04, test 3114
```
