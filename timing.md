# Who moves first?

Written 2026-12-30T04:04 UTC from the last 3 days of saved seconds. We look about once a second, so differences under a second can't be seen here.

## BTC: 37 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | -0.00 | -0.02 | -0.00 | -0.01 | -0.01 | 0.05 | 0.31 | 0.34 | 0.10 | 0.05 | 0.03 | Kalshi first by 2s |
| bitstamp | 0.00 | -0.01 | -0.01 | -0.00 | -0.01 | -0.03 | 0.33 | 0.33 | 0.10 | 0.04 | 0.03 | Kalshi first by 1s |
| index_est | 0.00 | -0.02 | -0.01 | -0.01 | -0.01 | 0.01 | 0.38 | 0.40 | 0.12 | 0.05 | 0.04 | Kalshi first by 2s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +0.4, +0.3, +0.2, +0.2, +0.1, +0.2 (448 jumps)
- bitstamp: -0.4, -0.4, -0.4, -0.6, -0.7, -0.7 (445 jumps)
- index_est: -0.0, -0.1, -0.1, -0.2, -0.4, -0.3 (377 jumps)

When Kalshi moves 3+ cents in a second (1711 times), Coinbase's move that way, in normal one-second moves: -0.1 in the 5 seconds before, +0.1 in the same second, +2.1 in the 5 seconds after.

Catch-up rule replayed: 34 bets, 15 won, -$79.54 (-23.2%).

## ETH: 34 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | 0.00 | -0.00 | -0.00 | -0.01 | -0.02 | 0.14 | 0.38 | 0.28 | 0.04 | 0.03 | 0.02 | Kalshi first by 1s |
| bitstamp | 0.00 | -0.01 | -0.00 | -0.00 | -0.02 | 0.01 | 0.39 | 0.30 | 0.06 | 0.03 | 0.02 | Kalshi first by 1s |
| index_est | 0.01 | -0.01 | -0.00 | -0.01 | -0.02 | 0.09 | 0.47 | 0.36 | 0.06 | 0.04 | 0.03 | Kalshi first by 1s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +1.0, +0.7, +0.7, +0.7, +0.6, +0.8 (382 jumps)
- bitstamp: +0.0, -0.3, -0.2, -0.2, -0.3, -0.3 (419 jumps)
- index_est: +0.4, +0.0, +0.2, -0.1, -0.1, +0.2 (320 jumps)

When Kalshi moves 3+ cents in a second (1495 times), Coinbase's move that way, in normal one-second moves: -0.1 in the 5 seconds before, +0.3 in the same second, +1.9 in the 5 seconds after.

Catch-up rule replayed: 29 bets, 11 won, -$99.24 (-33.7%).

## SOL: 34 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | 0.00 | -0.01 | -0.00 | 0.01 | -0.01 | 0.11 | 0.32 | 0.27 | 0.05 | 0.03 | -0.01 | Kalshi first by 1s |
| bitstamp | -0.00 | 0.01 | 0.00 | -0.02 | 0.00 | 0.02 | 0.43 | 0.32 | 0.07 | 0.03 | 0.01 | Kalshi first by 1s |
| index_est | -0.00 | 0.00 | 0.00 | -0.01 | -0.01 | 0.08 | 0.46 | 0.37 | 0.07 | 0.03 | 0.00 | Kalshi first by 1s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +0.9, +0.8, +0.8, +0.7, +0.6, +0.6 (345 jumps)
- bitstamp: +0.3, +0.2, +0.1, +0.2, +0.3, +0.3 (426 jumps)
- index_est: +0.4, +0.3, +0.3, +0.3, +0.3, +0.2 (346 jumps)

When Kalshi moves 3+ cents in a second (1332 times), Coinbase's move that way, in normal one-second moves: -0.1 in the 5 seconds before, +0.3 in the same second, +1.7 in the 5 seconds after.

Catch-up rule replayed: 30 bets, 14 won, -$55.18 (-18.3%).

All coins, catch-up replay: 93 bets, 40 won, -$233.96 (-24.9%), t -2.1 counting each window once. Gain 15 seconds later, after fees: -1.8 cents, t -2.6. A replay on slow prices, not the live test.
