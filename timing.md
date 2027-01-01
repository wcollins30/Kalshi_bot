# Who moves first?

Written 2027-01-01T04:04 UTC from the last 3 days of saved seconds. We look about once a second, so differences under a second can't be seen here.

## BTC: 200 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | -0.00 | -0.00 | -0.01 | -0.01 | -0.00 | 0.08 | 0.34 | 0.35 | 0.10 | 0.04 | 0.03 | Kalshi first by 2s |
| bitstamp | 0.00 | -0.01 | -0.01 | -0.00 | -0.00 | 0.01 | 0.40 | 0.33 | 0.09 | 0.03 | 0.02 | Kalshi first by 1s |
| index_est | -0.00 | -0.01 | -0.01 | -0.01 | -0.00 | 0.05 | 0.44 | 0.40 | 0.11 | 0.04 | 0.03 | Kalshi first by 1s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +0.5, +0.5, +0.5, +0.4, +0.3, +0.3 (2315 jumps)
- bitstamp: +0.0, +0.0, +0.0, -0.1, -0.2, -0.0 (2239 jumps)
- index_est: +0.3, +0.3, +0.2, +0.2, +0.1, +0.1 (2000 jumps)

When Kalshi moves 3+ cents in a second (8025 times), Coinbase's move that way, in normal one-second moves: -0.1 in the 5 seconds before, +0.2 in the same second, +2.3 in the 5 seconds after.

Catch-up rule replayed: 197 bets, 90 won, -$353.73 (-17.8%).

## ETH: 200 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | -0.00 | -0.01 | -0.01 | 0.00 | 0.00 | 0.14 | 0.40 | 0.30 | 0.04 | 0.01 | 0.02 | Kalshi first by 1s |
| bitstamp | 0.00 | -0.01 | -0.00 | -0.00 | -0.00 | 0.04 | 0.43 | 0.30 | 0.08 | 0.03 | 0.02 | Kalshi first by 1s |
| index_est | -0.00 | -0.01 | -0.01 | -0.00 | 0.00 | 0.11 | 0.50 | 0.37 | 0.07 | 0.02 | 0.02 | Kalshi first by 1s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +0.9, +0.9, +0.9, +0.9, +0.8, +0.7 (2048 jumps)
- bitstamp: +0.2, +0.1, +0.0, -0.0, -0.2, -0.2 (2040 jumps)
- index_est: +0.5, +0.4, +0.4, +0.3, +0.2, +0.1 (1781 jumps)

When Kalshi moves 3+ cents in a second (8031 times), Coinbase's move that way, in normal one-second moves: -0.1 in the 5 seconds before, +0.3 in the same second, +1.9 in the 5 seconds after.

Catch-up rule replayed: 192 bets, 104 won, $79.93 (+4.1%).

## SOL: 200 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.14 | 0.34 | 0.28 | 0.05 | 0.02 | 0.01 | Kalshi first by 1s |
| bitstamp | -0.00 | 0.01 | -0.01 | 0.01 | 0.00 | 0.04 | 0.47 | 0.31 | 0.07 | 0.02 | 0.01 | Kalshi first by 1s |
| index_est | -0.00 | 0.01 | -0.00 | 0.01 | 0.00 | 0.11 | 0.49 | 0.36 | 0.07 | 0.03 | 0.01 | Kalshi first by 1s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +1.1, +1.0, +1.0, +1.0, +0.9, +0.9 (2152 jumps)
- bitstamp: +0.2, +0.2, +0.3, +0.3, +0.3, +0.2 (2204 jumps)
- index_est: +0.6, +0.5, +0.5, +0.5, +0.5, +0.3 (1945 jumps)

When Kalshi moves 3+ cents in a second (7504 times), Coinbase's move that way, in normal one-second moves: -0.0 in the 5 seconds before, +0.4 in the same second, +1.8 in the 5 seconds after.

Catch-up rule replayed: 193 bets, 85 won, -$311.83 (-15.9%).

All coins, catch-up replay: 582 bets, 279 won, -$585.62 (-9.9%), t -2.1 counting each window once. Gain 15 seconds later, after fees: -1.7 cents, t -7.6. A replay on slow prices, not the live test.
