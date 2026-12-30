# Who moves first?

Written 2026-12-30T22:04 UTC from the last 3 days of saved seconds. We look about once a second, so differences under a second can't be seen here.

## BTC: 109 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | -0.00 | -0.01 | -0.01 | -0.01 | -0.00 | 0.06 | 0.33 | 0.34 | 0.11 | 0.05 | 0.03 | Kalshi first by 2s |
| bitstamp | 0.00 | -0.01 | -0.01 | 0.00 | -0.00 | -0.02 | 0.36 | 0.34 | 0.10 | 0.04 | 0.02 | Kalshi first by 1s |
| index_est | -0.00 | -0.01 | -0.01 | -0.01 | -0.00 | 0.02 | 0.41 | 0.40 | 0.13 | 0.06 | 0.03 | Kalshi first by 1s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +0.4, +0.5, +0.4, +0.3, +0.1, +0.2 (1288 jumps)
- bitstamp: -0.2, -0.2, -0.2, -0.3, -0.4, -0.3 (1278 jumps)
- index_est: +0.1, +0.1, +0.1, +0.0, -0.1, -0.0 (1105 jumps)

When Kalshi moves 3+ cents in a second (4792 times), Coinbase's move that way, in normal one-second moves: -0.2 in the 5 seconds before, +0.2 in the same second, +2.2 in the 5 seconds after.

Catch-up rule replayed: 105 bets, 48 won, -$188.72 (-17.8%).

## ETH: 106 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | -0.00 | -0.00 | -0.01 | -0.00 | 0.00 | 0.13 | 0.39 | 0.30 | 0.05 | 0.02 | 0.02 | Kalshi first by 1s |
| bitstamp | 0.00 | -0.01 | -0.01 | -0.01 | -0.01 | 0.03 | 0.41 | 0.31 | 0.08 | 0.03 | 0.02 | Kalshi first by 1s |
| index_est | 0.00 | -0.01 | -0.01 | -0.00 | -0.00 | 0.10 | 0.48 | 0.37 | 0.07 | 0.03 | 0.02 | Kalshi first by 1s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +1.0, +0.9, +0.9, +0.8, +0.6, +0.5 (1108 jumps)
- bitstamp: +0.1, -0.0, -0.1, -0.2, -0.3, -0.4 (1177 jumps)
- index_est: +0.4, +0.3, +0.2, +0.1, -0.1, -0.1 (958 jumps)

When Kalshi moves 3+ cents in a second (4575 times), Coinbase's move that way, in normal one-second moves: -0.1 in the 5 seconds before, +0.3 in the same second, +1.9 in the 5 seconds after.

Catch-up rule replayed: 98 bets, 54 won, $75.69 (+7.6%).

## SOL: 106 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | 0.00 | 0.00 | 0.00 | 0.00 | -0.00 | 0.13 | 0.34 | 0.27 | 0.06 | 0.02 | 0.00 | Kalshi first by 1s |
| bitstamp | 0.00 | 0.01 | -0.00 | -0.01 | 0.00 | 0.04 | 0.45 | 0.31 | 0.08 | 0.02 | 0.01 | Kalshi first by 1s |
| index_est | 0.00 | 0.01 | -0.00 | -0.00 | 0.00 | 0.11 | 0.48 | 0.36 | 0.08 | 0.03 | 0.01 | Kalshi first by 1s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +1.0, +0.9, +0.9, +0.8, +0.9, +0.8 (1139 jumps)
- bitstamp: +0.3, +0.2, +0.2, +0.3, +0.2, +0.1 (1164 jumps)
- index_est: +0.6, +0.5, +0.4, +0.3, +0.4, +0.2 (1038 jumps)

When Kalshi moves 3+ cents in a second (3797 times), Coinbase's move that way, in normal one-second moves: -0.1 in the 5 seconds before, +0.4 in the same second, +1.8 in the 5 seconds after.

Catch-up rule replayed: 99 bets, 46 won, -$164.43 (-16.4%).

All coins, catch-up replay: 302 bets, 148 won, -$277.45 (-9.1%), t -1.3 counting each window once. Gain 15 seconds later, after fees: -1.6 cents, t -4.7. A replay on slow prices, not the live test.
