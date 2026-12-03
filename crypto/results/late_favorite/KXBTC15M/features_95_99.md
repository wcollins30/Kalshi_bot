# What separates winning 95-99c bets? (KXBTC15M)

One bet per market: first minute in the last 10 minutes a side's ask is 95-99c. $10 per bet, taker fee. Train = oldest 2/3, test = newest 1/3 (never used to pick anything).

- All bets, train: 5029 bets, win 97.1% (±0.5%), break-even ~97.1%, $-21 (-0.0%)
- All bets, test: 2515 bets, win 96.9% (±0.7%), break-even ~97.1%, $-72 (-0.3%)

## One feature at a time (cutoffs set on train)
A feature is only interesting if the same bucket is good in BOTH train and test.

### mins_left
- <= 3: train 2304 bets, win 97.0% (±0.7%), break-even ~97.6%, $-126 (-0.6%) | test 1095 bets, win 96.4% (±1.1%), break-even ~97.6%, $-124 (-1.2%)
- 3 to 5: train 1471 bets, win 96.9% (±0.9%), break-even ~96.9%, $-4 (-0.0%) | test 653 bets, win 97.5% (±1.2%), break-even ~97.0%, $36 (+0.6%)
- > 5: train 1254 bets, win 97.4% (±0.9%), break-even ~96.5%, $109 (+0.9%) | test 767 bets, win 96.9% (±1.2%), break-even ~96.7%, $17 (+0.2%)

### spread
- <= 0.001: train 3314 bets, win 97.0% (±0.6%), break-even ~97.1%, $-30 (-0.1%) | test 2417 bets, win 96.8% (±0.7%), break-even ~97.1%, $-79 (-0.3%)
- 0.001 to 0.002: train 686 bets, win 97.5% (±1.2%), break-even ~97.2%, $24 (+0.4%) | test 54 bets, win 98.1% (±3.6%), break-even ~97.2%, $5 (+1.0%)
- > 0.002: train 1029 bets, win 97.0% (±1.0%), break-even ~97.1%, $-15 (-0.1%) | test 44 bets, win 97.7% (±4.4%), break-even ~97.3%, $2 (+0.4%)

### mom3
- <= 0.117: train 1539 bets, win 97.5% (±0.8%), break-even ~97.0%, $68 (+0.5%) | test 728 bets, win 96.2% (±1.4%), break-even ~97.0%, $-62 (-0.9%)
- 0.117 to 0.246: train 1524 bets, win 97.3% (±0.8%), break-even ~97.2%, $21 (+0.1%) | test 740 bets, win 97.0% (±1.2%), break-even ~97.3%, $-23 (-0.3%)
- > 0.246: train 1524 bets, win 96.7% (±0.9%), break-even ~97.3%, $-101 (-0.7%) | test 724 bets, win 96.5% (±1.3%), break-even ~97.4%, $-59 (-0.8%)

### vol30
- <= 3.052: train 1677 bets, win 96.9% (±0.8%), break-even ~97.1%, $-33 (-0.2%) | test 640 bets, win 97.5% (±1.2%), break-even ~97.2%, $18 (+0.3%)
- 3.052 to 4.762: train 1676 bets, win 97.4% (±0.8%), break-even ~97.1%, $55 (+0.3%) | test 757 bets, win 96.2% (±1.4%), break-even ~97.1%, $-70 (-1.0%)
- > 4.762: train 1676 bets, win 96.8% (±0.8%), break-even ~97.1%, $-42 (-0.3%) | test 1118 bets, win 97.0% (±1.0%), break-even ~97.1%, $-20 (-0.2%)

### btc_ret5
- <= 3.35: train 1678 bets, win 96.8% (±0.8%), break-even ~97.2%, $-52 (-0.3%) | test 790 bets, win 97.2% (±1.1%), break-even ~97.2%, $2 (+0.0%)
- 3.35 to 10.63: train 1675 bets, win 97.0% (±0.8%), break-even ~97.1%, $-25 (-0.2%) | test 708 bets, win 95.6% (±1.5%), break-even ~97.2%, $-111 (-1.6%)
- > 10.63: train 1676 bets, win 97.4% (±0.8%), break-even ~97.0%, $56 (+0.3%) | test 1017 bets, win 97.4% (±1.0%), break-even ~97.1%, $37 (+0.4%)

### z
- <= 1.4: train 1678 bets, win 96.4% (±0.9%), break-even ~97.0%, $-107 (-0.7%) | test 706 bets, win 96.0% (±1.4%), break-even ~97.0%, $-69 (-1.0%)
- 1.4 to 1.898: train 1675 bets, win 97.0% (±0.8%), break-even ~97.0%, $0 (+0.0%) | test 974 bets, win 96.7% (±1.1%), break-even ~97.0%, $-32 (-0.3%)
- > 1.898: train 1672 bets, win 97.8% (±0.7%), break-even ~97.3%, $84 (+0.5%) | test 835 bets, win 97.7% (±1.0%), break-even ~97.4%, $30 (+0.4%)

### edge_model
- <= -0.0479: train 1678 bets, win 96.4% (±0.9%), break-even ~97.2%, $-126 (-0.8%) | test 723 bets, win 96.3% (±1.4%), break-even ~97.2%, $-71 (-1.0%)
- -0.0479 to 0.0016: train 1675 bets, win 97.0% (±0.8%), break-even ~97.2%, $-29 (-0.2%) | test 991 bets, win 96.7% (±1.1%), break-even ~97.2%, $-54 (-0.6%)
- > 0.0016: train 1672 bets, win 97.7% (±0.7%), break-even ~96.9%, $133 (+0.8%) | test 801 bets, win 97.6% (±1.1%), break-even ~97.0%, $52 (+0.7%)

### us_hours
- = 0: train 3336 bets, win 97.3% (±0.5%), break-even ~97.1%, $69 (+0.2%) | test 1683 bets, win 96.9% (±0.8%), break-even ~97.1%, $-34 (-0.2%)
- = 1: train 1693 bets, win 96.6% (±0.9%), break-even ~97.1%, $-90 (-0.5%) | test 832 bets, win 96.8% (±1.2%), break-even ~97.2%, $-38 (-0.5%)

### is_yes
- = 0: train 2526 bets, win 96.9% (±0.7%), break-even ~97.1%, $-60 (-0.2%) | test 1290 bets, win 96.6% (±1.0%), break-even ~97.1%, $-72 (-0.6%)
- = 1: train 2503 bets, win 97.2% (±0.6%), break-even ~97.1%, $39 (+0.2%) | test 1225 bets, win 97.1% (±0.9%), break-even ~97.1%, $0 (+0.0%)

## Combined model (logistic regression, fit on train only)
Weights (+ = more likely to win): mins_left +0.05, spread +0.02, mom3 -0.02, vol30 -0.00, btc_ret5 +0.01, z +0.13, us_hours -0.04, is_yes +0.06, price +0.16

- Bet only when model says win chance > price + fee + 0.00: train 122 bets, win 97.5% (±2.7%), break-even ~96.0%, $19 (+1.6%) | **test 38 bets, win 92.1% (±8.6%), break-even ~95.9%, $-15 (-4.0%)**
- Bet only when model says win chance > price + fee + 0.01: train 24 bets, win 100.0% (±0.0%), break-even ~95.9%, $10 (+4.2%) | **test 6 bets, win 100.0% (±0.0%), break-even ~95.9%, $2 (+4.2%)**
- Bet only when model says win chance > price + fee + 0.01: train 4 bets, win 100.0% (±0.0%), break-even ~95.5%, $2 (+4.7%) | **test 0 bets**
- Bet only when model says win chance > price + fee + 0.02: train 0 bets | **test 0 bets**


## Data log
```
=== Feature analysis KXBTC15M: 10170 markets with quotes ===
  /markets: 6417 markets
  /historical/markets: 27725 markets
  strikes found for 10166 markets
  coinbase 1-minute prices: 260631
  bets (first touch 95-99c in last 10 min): 7544; train 5029 to 2026-10-02, test 2515
```
