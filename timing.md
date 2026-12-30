# Who moves first?

Written 2026-12-30T16:04 UTC from the last 3 days of saved seconds. We look about once a second, so differences under a second can't be seen here.

## BTC: 85 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | 0.00 | -0.01 | -0.00 | -0.01 | 0.00 | 0.06 | 0.32 | 0.34 | 0.11 | 0.05 | 0.03 | Kalshi first by 2s |
| bitstamp | 0.00 | -0.01 | -0.01 | 0.00 | 0.00 | -0.02 | 0.35 | 0.32 | 0.10 | 0.04 | 0.03 | Kalshi first by 1s |
| index_est | 0.00 | -0.01 | -0.01 | -0.00 | 0.00 | 0.02 | 0.40 | 0.40 | 0.12 | 0.06 | 0.04 | Kalshi first by 2s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +0.3, +0.4, +0.4, +0.4, +0.2, +0.4 (978 jumps)
- bitstamp: -0.2, -0.2, -0.2, -0.3, -0.3, -0.2 (990 jumps)
- index_est: +0.0, +0.1, +0.1, +0.1, -0.1, +0.1 (838 jumps)

When Kalshi moves 3+ cents in a second (3457 times), Coinbase's move that way, in normal one-second moves: -0.1 in the 5 seconds before, +0.1 in the same second, +2.2 in the 5 seconds after.

Catch-up rule replayed: 81 bets, 36 won, -$175.62 (-21.5%).

## ETH: 82 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | 0.00 | -0.01 | -0.01 | -0.00 | 0.00 | 0.13 | 0.38 | 0.30 | 0.05 | 0.02 | 0.02 | Kalshi first by 1s |
| bitstamp | 0.01 | -0.02 | -0.01 | -0.00 | -0.01 | 0.03 | 0.39 | 0.31 | 0.07 | 0.04 | 0.02 | Kalshi first by 1s |
| index_est | 0.00 | -0.01 | -0.01 | -0.00 | -0.01 | 0.09 | 0.47 | 0.37 | 0.07 | 0.03 | 0.03 | Kalshi first by 1s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +0.9, +0.8, +0.8, +0.7, +0.6, +0.5 (867 jumps)
- bitstamp: +0.1, -0.1, -0.1, -0.2, -0.3, -0.3 (954 jumps)
- index_est: +0.4, +0.2, +0.2, -0.0, -0.1, -0.1 (763 jumps)

When Kalshi moves 3+ cents in a second (3355 times), Coinbase's move that way, in normal one-second moves: -0.1 in the 5 seconds before, +0.3 in the same second, +2.0 in the 5 seconds after.

Catch-up rule replayed: 75 bets, 40 won, $33.66 (+4.4%).

## SOL: 82 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | 0.01 | 0.00 | 0.00 | 0.00 | -0.01 | 0.13 | 0.33 | 0.27 | 0.06 | 0.02 | 0.00 | Kalshi first by 1s |
| bitstamp | 0.00 | 0.01 | -0.00 | -0.01 | 0.00 | 0.04 | 0.45 | 0.31 | 0.08 | 0.03 | 0.01 | Kalshi first by 1s |
| index_est | 0.00 | 0.01 | -0.00 | -0.00 | -0.00 | 0.10 | 0.47 | 0.35 | 0.08 | 0.03 | 0.01 | Kalshi first by 1s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +1.1, +0.9, +0.9, +0.9, +0.9, +0.9 (824 jumps)
- bitstamp: +0.3, +0.3, +0.2, +0.3, +0.3, +0.3 (933 jumps)
- index_est: +0.6, +0.5, +0.4, +0.3, +0.4, +0.3 (818 jumps)

When Kalshi moves 3+ cents in a second (2903 times), Coinbase's move that way, in normal one-second moves: -0.1 in the 5 seconds before, +0.4 in the same second, +1.8 in the 5 seconds after.

Catch-up rule replayed: 75 bets, 37 won, -$93.26 (-12.3%).

All coins, catch-up replay: 231 bets, 113 won, -$235.21 (-10.1%), t -1.3 counting each window once. Gain 15 seconds later, after fees: -1.7 cents, t -4.4. A replay on slow prices, not the live test.
