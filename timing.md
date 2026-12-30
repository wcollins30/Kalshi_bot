# Who moves first?

Written 2026-12-30T10:04 UTC from the last 3 days of saved seconds. We look about once a second, so differences under a second can't be seen here.

## BTC: 61 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | 0.00 | -0.02 | 0.00 | -0.01 | -0.00 | 0.05 | 0.32 | 0.34 | 0.11 | 0.05 | 0.04 | Kalshi first by 2s |
| bitstamp | 0.01 | -0.01 | -0.01 | 0.00 | -0.01 | -0.02 | 0.35 | 0.33 | 0.10 | 0.04 | 0.03 | Kalshi first by 1s |
| index_est | 0.00 | -0.01 | -0.01 | -0.01 | -0.01 | 0.01 | 0.39 | 0.40 | 0.13 | 0.06 | 0.04 | Kalshi first by 2s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +0.4, +0.4, +0.3, +0.2, +0.1, +0.2 (734 jumps)
- bitstamp: -0.3, -0.3, -0.3, -0.4, -0.4, -0.4 (746 jumps)
- index_est: +0.0, -0.0, -0.1, -0.1, -0.2, -0.1 (621 jumps)

When Kalshi moves 3+ cents in a second (2574 times), Coinbase's move that way, in normal one-second moves: -0.2 in the 5 seconds before, +0.1 in the same second, +2.2 in the 5 seconds after.

Catch-up rule replayed: 57 bets, 23 won, -$183.34 (-31.9%).

## ETH: 58 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | 0.00 | -0.01 | -0.01 | -0.01 | -0.00 | 0.13 | 0.39 | 0.29 | 0.05 | 0.02 | 0.02 | Kalshi first by 1s |
| bitstamp | 0.01 | -0.01 | -0.01 | -0.00 | -0.02 | 0.02 | 0.41 | 0.30 | 0.06 | 0.03 | 0.02 | Kalshi first by 1s |
| index_est | 0.01 | -0.02 | -0.01 | -0.01 | -0.01 | 0.09 | 0.48 | 0.36 | 0.07 | 0.03 | 0.03 | Kalshi first by 1s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +0.9, +0.7, +0.7, +0.6, +0.5, +0.4 (628 jumps)
- bitstamp: +0.1, -0.2, -0.1, -0.2, -0.3, -0.4 (685 jumps)
- index_est: +0.4, +0.1, +0.2, -0.1, -0.2, -0.2 (548 jumps)

When Kalshi moves 3+ cents in a second (2404 times), Coinbase's move that way, in normal one-second moves: -0.1 in the 5 seconds before, +0.3 in the same second, +1.9 in the 5 seconds after.

Catch-up rule replayed: 51 bets, 25 won, -$38.62 (-7.5%).

## SOL: 58 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | 0.01 | 0.00 | -0.00 | 0.01 | -0.00 | 0.12 | 0.33 | 0.27 | 0.05 | 0.03 | 0.00 | Kalshi first by 1s |
| bitstamp | 0.00 | 0.01 | -0.00 | -0.01 | 0.00 | 0.03 | 0.44 | 0.32 | 0.08 | 0.02 | 0.01 | Kalshi first by 1s |
| index_est | 0.00 | 0.01 | -0.00 | 0.00 | -0.00 | 0.10 | 0.46 | 0.36 | 0.08 | 0.03 | 0.01 | Kalshi first by 1s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +1.0, +0.9, +0.9, +0.8, +0.8, +0.9 (602 jumps)
- bitstamp: +0.3, +0.3, +0.3, +0.4, +0.4, +0.4 (668 jumps)
- index_est: +0.5, +0.4, +0.4, +0.3, +0.4, +0.3 (567 jumps)

When Kalshi moves 3+ cents in a second (2050 times), Coinbase's move that way, in normal one-second moves: -0.1 in the 5 seconds before, +0.4 in the same second, +1.8 in the 5 seconds after.

Catch-up rule replayed: 52 bets, 23 won, -$108.57 (-20.6%).

All coins, catch-up replay: 160 bets, 71 won, -$330.52 (-20.4%), t -2.4 counting each window once. Gain 15 seconds later, after fees: -1.8 cents, t -3.7. A replay on slow prices, not the live test.
