# What separates winning 77-85c bets? (KXBTC15M)

One bet per market: first minute in the last 10 minutes a side's ask is 77-85c. $10 per bet, taker fee. Train = oldest 2/3, test = newest 1/3 (never used to pick anything).

- All bets, train: 4910 bets, win 82.0% (±1.1%), break-even ~82.0%, $8 (+0.0%)
- All bets, test: 2456 bets, win 79.2% (±1.6%), break-even ~81.8%, $-743 (-3.1%)

## One feature at a time (cutoffs set on train)
A feature is only interesting if the same bucket is good in BOTH train and test.

### mins_left
- <= 7: train 2115 bets, win 80.8% (±1.7%), break-even ~82.0%, $-330 (-1.6%) | test 1002 bets, win 79.0% (±2.5%), break-even ~81.8%, $-325 (-3.4%)
- 7 to 9: train 1518 bets, win 83.0% (±1.9%), break-even ~81.8%, $218 (+1.5%) | test 803 bets, win 80.9% (±2.7%), break-even ~81.7%, $-74 (-1.0%)
- > 9: train 1277 bets, win 82.8% (±2.1%), break-even ~82.0%, $120 (+1.0%) | test 651 bets, win 77.4% (±3.2%), break-even ~81.9%, $-345 (-5.5%)

### spread
- <= 0.01: train 4742 bets, win 81.9% (±1.1%), break-even ~82.0%, $-26 (-0.1%) | test 2451 bets, win 79.2% (±1.6%), break-even ~81.8%, $-756 (-3.2%)
- 0.01 to 0.01: train 0 bets | test 0 bets
- > 0.01: train 168 bets, win 83.3% (±5.6%), break-even ~81.7%, $34 (+2.1%) | test 5 bets, win 100.0% (±0.0%), break-even ~79.2%, $12 (+26.2%)

### mom3
- <= 0.15: train 711 bets, win 80.3% (±2.9%), break-even ~81.7%, $-118 (-1.7%) | test 334 bets, win 76.0% (±4.6%), break-even ~81.4%, $-216 (-6.7%)
- 0.15 to 0.29: train 749 bets, win 82.5% (±2.7%), break-even ~82.1%, $36 (+0.5%) | test 359 bets, win 77.7% (±4.3%), break-even ~82.0%, $-173 (-5.0%)
- > 0.29: train 655 bets, win 79.2% (±3.1%), break-even ~82.3%, $-248 (-3.9%) | test 309 bets, win 83.8% (±4.1%), break-even ~82.1%, $65 (+2.2%)

### vol30
- <= 2.98: train 1638 bets, win 83.3% (±1.8%), break-even ~81.9%, $276 (+1.7%) | test 645 bets, win 80.0% (±3.1%), break-even ~81.7%, $-120 (-1.9%)
- 2.98 to 4.679: train 1637 bets, win 80.7% (±1.9%), break-even ~82.0%, $-253 (-1.6%) | test 733 bets, win 79.0% (±2.9%), break-even ~81.8%, $-242 (-3.4%)
- > 4.679: train 1635 bets, win 81.9% (±1.9%), break-even ~82.0%, $-14 (-0.1%) | test 1078 bets, win 78.9% (±2.4%), break-even ~81.9%, $-382 (-3.7%)

### btc_ret5
- <= 3.97: train 1637 bets, win 82.8% (±1.8%), break-even ~81.7%, $208 (+1.3%) | test 707 bets, win 77.8% (±3.1%), break-even ~81.4%, $-303 (-4.4%)
- 3.97 to 9.22: train 1637 bets, win 80.9% (±1.9%), break-even ~81.8%, $-175 (-1.1%) | test 761 bets, win 79.6% (±2.9%), break-even ~81.7%, $-183 (-2.5%)
- > 9.22: train 1636 bets, win 82.2% (±1.9%), break-even ~82.3%, $-25 (-0.2%) | test 988 bets, win 80.0% (±2.5%), break-even ~82.2%, $-258 (-2.7%)

### z
- <= 0.658: train 1643 bets, win 80.2% (±1.9%), break-even ~81.1%, $-170 (-1.1%) | test 721 bets, win 77.1% (±3.1%), break-even ~80.9%, $-327 (-4.7%)
- 0.658 to 0.884: train 1634 bets, win 81.1% (±1.9%), break-even ~82.0%, $-175 (-1.1%) | test 977 bets, win 78.3% (±2.6%), break-even ~81.7%, $-388 (-4.1%)
- > 0.884: train 1629 bets, win 84.6% (±1.8%), break-even ~82.8%, $344 (+2.2%) | test 758 bets, win 82.5% (±2.7%), break-even ~82.9%, $-28 (-0.4%)

### edge_model
- <= -0.0607: train 1636 bets, win 80.1% (±1.9%), break-even ~82.0%, $-369 (-2.3%) | test 712 bets, win 79.2% (±3.0%), break-even ~82.0%, $-232 (-3.4%)
- -0.0607 to 0.0006: train 1638 bets, win 82.4% (±1.8%), break-even ~82.0%, $80 (+0.5%) | test 943 bets, win 77.8% (±2.7%), break-even ~81.8%, $-435 (-4.8%)
- > 0.0006: train 1632 bets, win 83.4% (±1.8%), break-even ~81.9%, $288 (+1.8%) | test 801 bets, win 80.9% (±2.7%), break-even ~81.8%, $-77 (-1.0%)

### us_hours
- = 0: train 3226 bets, win 82.4% (±1.3%), break-even ~81.9%, $168 (+0.5%) | test 1644 bets, win 79.7% (±1.9%), break-even ~81.8%, $-398 (-2.5%)
- = 1: train 1684 bets, win 81.2% (±1.9%), break-even ~82.0%, $-160 (-1.0%) | test 812 bets, win 78.3% (±2.8%), break-even ~82.0%, $-345 (-4.4%)

### is_yes
- = 0: train 2493 bets, win 82.1% (±1.5%), break-even ~81.9%, $41 (+0.2%) | test 1262 bets, win 80.0% (±2.2%), break-even ~81.8%, $-275 (-2.3%)
- = 1: train 2417 bets, win 81.9% (±1.5%), break-even ~82.0%, $-33 (-0.1%) | test 1194 bets, win 78.5% (±2.3%), break-even ~81.8%, $-468 (-4.1%)

## Combined model (logistic regression, fit on train only)
Weights (+ = more likely to win): mins_left +0.05, spread +0.05, vol30 +0.02, btc_ret5 -0.05, z +0.10, us_hours -0.03, is_yes +0.03, price +0.15

- Bet only when model says win chance > price + fee + 0.00: train 2377 bets, win 83.4% (±1.5%), break-even ~82.0%, $405 (+1.8%) | **test 1225 bets, win 79.6% (±2.3%), break-even ~81.9%, $-330 (-2.8%)**
- Bet only when model says win chance > price + fee + 0.02: train 465 bets, win 86.2% (±3.1%), break-even ~81.7%, $251 (+5.6%) | **test 151 bets, win 81.5% (±6.2%), break-even ~81.7%, $-7 (-0.5%)**
- Bet only when model says win chance > price + fee + 0.04: train 72 bets, win 94.4% (±5.3%), break-even ~81.5%, $111 (+15.9%) | **test 17 bets, win 76.5% (±20.2%), break-even ~80.5%, $-7 (-4.6%)**
- Bet only when model says win chance > price + fee + 0.06: train 9 bets, win 77.8% (±27.2%), break-even ~80.5%, $-3 (-3.4%) | **test 1 bets, win 100.0% (±0.0%), break-even ~83.1%, $2 (+20.4%)**


## Data log
```
=== Feature analysis KXBTC15M: 10170 markets with quotes ===
  /markets: 6417 markets
  /historical/markets: 27725 markets
  strikes found for 10166 markets
  coinbase 1-minute prices: 260631
  bets (first touch 77-85c in last 10 min): 7366; train 4910 to 2026-10-04, test 2456
```
