# Who moves first?

Written 2026-12-30T01:49 UTC from the last 3 days of saved seconds. We look about once a second, so differences under a second can't be seen here.

## BTC: 28 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | 0.00 | -0.02 | -0.00 | -0.01 | -0.02 | 0.05 | 0.31 | 0.34 | 0.10 | 0.05 | 0.03 | Kalshi first by 2s |
| bitstamp | 0.00 | -0.01 | -0.01 | -0.00 | -0.01 | -0.03 | 0.32 | 0.34 | 0.10 | 0.04 | 0.03 | Kalshi first by 2s |
| index_est | 0.00 | -0.01 | -0.01 | -0.01 | -0.02 | 0.01 | 0.37 | 0.40 | 0.12 | 0.05 | 0.03 | Kalshi first by 2s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +0.4, +0.3, +0.1, +0.1, +0.0, +0.2 (367 jumps)
- bitstamp: -0.4, -0.5, -0.5, -0.6, -0.6, -0.7 (358 jumps)
- index_est: +0.1, -0.0, -0.1, -0.2, -0.3, -0.1 (312 jumps)

When Kalshi moves 3+ cents in a second (1417 times), Coinbase's move that way, in normal one-second moves: -0.2 in the 5 seconds before, +0.1 in the same second, +2.1 in the 5 seconds after.

Catch-up rule replayed: 27 bets, 13 won, -$44.33 (-16.3%).

## ETH: 25 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | 0.00 | 0.01 | -0.00 | -0.01 | -0.02 | 0.13 | 0.37 | 0.29 | 0.04 | 0.03 | 0.03 | Kalshi first by 1s |
| bitstamp | 0.01 | -0.01 | -0.00 | 0.00 | -0.03 | 0.00 | 0.37 | 0.31 | 0.06 | 0.03 | 0.02 | Kalshi first by 1s |
| index_est | 0.01 | -0.00 | -0.00 | -0.01 | -0.03 | 0.08 | 0.45 | 0.37 | 0.06 | 0.04 | 0.03 | Kalshi first by 1s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +1.0, +0.8, +0.8, +0.7, +0.7, +1.0 (300 jumps)
- bitstamp: +0.0, -0.3, -0.2, -0.2, -0.3, -0.2 (333 jumps)
- index_est: +0.5, +0.1, +0.2, -0.1, +0.1, +0.5 (259 jumps)

When Kalshi moves 3+ cents in a second (1236 times), Coinbase's move that way, in normal one-second moves: -0.1 in the 5 seconds before, +0.3 in the same second, +1.8 in the 5 seconds after.

Catch-up rule replayed: 22 bets, 7 won, -$98.61 (-44.1%).

## SOL: 25 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | 0.00 | -0.01 | 0.01 | 0.01 | -0.00 | 0.11 | 0.32 | 0.27 | 0.05 | 0.03 | -0.01 | Kalshi first by 1s |
| bitstamp | -0.01 | 0.02 | 0.01 | -0.01 | -0.01 | 0.01 | 0.41 | 0.34 | 0.07 | 0.03 | 0.01 | Kalshi first by 1s |
| index_est | -0.01 | 0.01 | 0.01 | -0.00 | -0.01 | 0.08 | 0.44 | 0.37 | 0.07 | 0.03 | -0.00 | Kalshi first by 1s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +1.0, +0.9, +0.8, +0.8, +0.8, +0.8 (267 jumps)
- bitstamp: +0.3, +0.2, +0.0, +0.2, +0.2, +0.3 (307 jumps)
- index_est: +0.4, +0.3, +0.3, +0.3, +0.3, +0.4 (252 jumps)

When Kalshi moves 3+ cents in a second (1111 times), Coinbase's move that way, in normal one-second moves: -0.0 in the 5 seconds before, +0.3 in the same second, +1.6 in the 5 seconds after.

Catch-up rule replayed: 23 bets, 11 won, -$37.15 (-16.1%).

All coins, catch-up replay: 72 bets, 31 won, -$180.09 (-24.8%), t -1.8 counting each window once. Gain 15 seconds later, after fees: -1.9 cents, t -2.4. A replay on slow prices, not the live test.
