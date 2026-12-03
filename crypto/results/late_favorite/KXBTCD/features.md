# What separates winning 77-85c bets? (KXBTCD)

One bet per market: first minute in the last 30 minutes a side's ask is 77-85c. $10 per bet, taker fee. Train = oldest 2/3, test = newest 1/3 (never used to pick anything).

- All bets, train: 3017 bets, win 81.4% (±1.4%), break-even ~82.0%, $-205 (-0.7%)
- All bets, test: 1509 bets, win 82.2% (±1.9%), break-even ~82.0%, $54 (+0.4%)

## One feature at a time (cutoffs set on train)
A feature is only interesting if the same bucket is good in BOTH train and test.

### mins_left
- <= 22: train 1014 bets, win 81.6% (±2.4%), break-even ~81.8%, $-27 (-0.3%) | test 549 bets, win 82.9% (±3.2%), break-even ~81.9%, $63 (+1.2%)
- 22 to 29: train 1314 bets, win 81.1% (±2.1%), break-even ~82.0%, $-145 (-1.1%) | test 656 bets, win 84.6% (±2.8%), break-even ~81.9%, $210 (+3.3%)
- > 29: train 689 bets, win 81.7% (±2.9%), break-even ~82.2%, $-34 (-0.5%) | test 304 bets, win 76.0% (±4.8%), break-even ~82.2%, $-219 (-7.5%)

### spread
- <= 0.01: train 2849 bets, win 81.5% (±1.4%), break-even ~82.0%, $-183 (-0.7%) | test 1439 bets, win 82.3% (±2.0%), break-even ~82.0%, $55 (+0.4%)
- 0.01 to 0.01: train 0 bets | test 0 bets
- > 0.01: train 168 bets, win 80.4% (±6.0%), break-even ~81.7%, $-23 (-1.4%) | test 70 bets, win 81.4% (±9.1%), break-even ~81.9%, $-1 (-0.1%)

### mom3
- <= -0.04: train 595 bets, win 84.2% (±2.9%), break-even ~83.2%, $72 (+1.3%) | test 327 bets, win 89.9% (±3.3%), break-even ~83.0%, $263 (+8.3%)
- -0.04 to 0.16: train 589 bets, win 81.2% (±3.2%), break-even ~80.9%, $17 (+0.3%) | test 274 bets, win 77.7% (±4.9%), break-even ~80.8%, $-96 (-3.6%)
- > 0.16: train 539 bets, win 80.1% (±3.4%), break-even ~81.5%, $-89 (-1.7%) | test 310 bets, win 82.3% (±4.3%), break-even ~81.6%, $25 (+0.9%)

### vol30
- <= 3.72: train 1007 bets, win 80.5% (±2.4%), break-even ~81.9%, $-162 (-1.7%) | test 106 bets, win 85.8% (±6.6%), break-even ~81.7%, $55 (+5.3%)
- 3.72 to 5.721: train 1006 bets, win 82.1% (±2.4%), break-even ~82.0%, $5 (+0.1%) | test 396 bets, win 84.8% (±3.5%), break-even ~81.9%, $137 (+3.6%)
- > 5.721: train 1004 bets, win 81.6% (±2.4%), break-even ~82.1%, $-49 (-0.5%) | test 1007 bets, win 80.8% (±2.4%), break-even ~82.0%, $-137 (-1.4%)

### btc_ret5
- <= -4.8: train 1006 bets, win 83.2% (±2.3%), break-even ~82.7%, $55 (+0.6%) | test 596 bets, win 85.6% (±2.8%), break-even ~82.7%, $205 (+3.6%)
- -4.8 to 6.51: train 1006 bets, win 80.4% (±2.5%), break-even ~81.8%, $-154 (-1.6%) | test 279 bets, win 82.1% (±4.5%), break-even ~81.6%, $23 (+0.8%)
- > 6.51: train 1005 bets, win 80.6% (±2.4%), break-even ~81.5%, $-106 (-1.1%) | test 634 bets, win 79.2% (±3.2%), break-even ~81.5%, $-173 (-2.8%)

### z
- <= 0.682: train 1008 bets, win 78.7% (±2.5%), break-even ~80.8%, $-259 (-2.7%) | test 536 bets, win 82.6% (±3.2%), break-even ~80.9%, $113 (+2.2%)
- 0.682 to 0.852: train 1007 bets, win 82.2% (±2.4%), break-even ~82.1%, $22 (+0.2%) | test 529 bets, win 81.7% (±3.3%), break-even ~82.1%, $-23 (-0.5%)
- > 0.852: train 1002 bets, win 83.3% (±2.3%), break-even ~83.1%, $32 (+0.3%) | test 444 bets, win 82.4% (±3.5%), break-even ~83.2%, $-36 (-0.8%)

### edge_model
- <= -0.055: train 1007 bets, win 80.9% (±2.4%), break-even ~82.2%, $-146 (-1.5%) | test 518 bets, win 82.2% (±3.3%), break-even ~82.2%, $4 (+0.1%)
- -0.055 to -0.0091: train 1007 bets, win 81.4% (±2.4%), break-even ~82.0%, $-56 (-0.6%) | test 552 bets, win 83.0% (±3.1%), break-even ~81.9%, $72 (+1.4%)
- > -0.0091: train 1003 bets, win 81.9% (±2.4%), break-even ~81.8%, $-3 (-0.0%) | test 439 bets, win 81.3% (±3.6%), break-even ~81.8%, $-23 (-0.5%)

### us_hours
- = 0: train 1675 bets, win 81.9% (±1.8%), break-even ~82.0%, $-13 (-0.1%) | test 921 bets, win 83.3% (±2.4%), break-even ~82.0%, $152 (+1.7%)
- = 1: train 1342 bets, win 80.8% (±2.1%), break-even ~82.0%, $-192 (-1.5%) | test 588 bets, win 80.6% (±3.2%), break-even ~82.0%, $-97 (-1.7%)

### is_yes
- = 0: train 1518 bets, win 81.1% (±2.0%), break-even ~82.0%, $-149 (-1.0%) | test 741 bets, win 83.4% (±2.7%), break-even ~81.9%, $138 (+1.9%)
- = 1: train 1499 bets, win 81.7% (±2.0%), break-even ~82.0%, $-57 (-0.4%) | test 768 bets, win 81.1% (±2.8%), break-even ~82.1%, $-84 (-1.1%)

## Combined model (logistic regression, fit on train only)
Weights (+ = more likely to win): mins_left +0.02, spread +0.01, vol30 +0.02, btc_ret5 -0.06, z +0.05, us_hours -0.05, is_yes +0.03, price +0.13

- Bet only when model says win chance > price + fee + 0.00: train 938 bets, win 82.3% (±2.4%), break-even ~81.3%, $109 (+1.2%) | **test 597 bets, win 82.7% (±3.0%), break-even ~81.5%, $86 (+1.5%)**
- Bet only when model says win chance > price + fee + 0.02: train 62 bets, win 83.9% (±9.2%), break-even ~81.2%, $21 (+3.5%) | **test 90 bets, win 85.6% (±7.3%), break-even ~81.5%, $45 (+5.2%)**
- Bet only when model says win chance > price + fee + 0.04: train 5 bets, win 100.0% (±0.0%), break-even ~81.5%, $11 (+22.8%) | **test 13 bets, win 84.6% (±19.6%), break-even ~81.9%, $4 (+3.1%)**
- Bet only when model says win chance > price + fee + 0.06: train 1 bets, win 100.0% (±0.0%), break-even ~78.2%, $3 (+27.8%) | **test 4 bets, win 75.0% (±42.4%), break-even ~80.2%, $-3 (-6.5%)**


## Data log
```
=== Feature analysis KXBTCD: 13771 markets with quotes ===
  /markets: 290636 markets
  /historical/markets: 1421397 markets
  strikes found for 13771 markets
  coinbase 1-minute prices: 130986
  bets (first touch 77-85c in last 30 min): 4526; train 3017 to 2026-11-07, test 1509
```
