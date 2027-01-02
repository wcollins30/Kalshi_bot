# Who moves first?

Written 2027-01-02T04:04 UTC from the last 3 days of saved seconds. We look about once a second, so differences under a second can't be seen here.

## BTC: 200 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | 0.09 | 0.34 | 0.34 | 0.09 | 0.04 | 0.03 | Kalshi first by 1s |
| bitstamp | -0.00 | -0.01 | -0.01 | -0.01 | -0.01 | 0.02 | 0.41 | 0.31 | 0.07 | 0.02 | 0.01 | Kalshi first by 1s |
| index_est | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | 0.06 | 0.46 | 0.39 | 0.10 | 0.04 | 0.02 | Kalshi first by 1s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +0.6, +0.5, +0.4, +0.4, +0.3, +0.3 (2303 jumps)
- bitstamp: +0.1, +0.0, -0.1, -0.1, -0.3, -0.2 (2333 jumps)
- index_est: +0.4, +0.3, +0.2, +0.1, -0.1, -0.1 (2125 jumps)

When Kalshi moves 3+ cents in a second (7728 times), Coinbase's move that way, in normal one-second moves: -0.1 in the 5 seconds before, +0.2 in the same second, +2.3 in the 5 seconds after.

Catch-up rule replayed: 200 bets, 85 won, -$405.80 (-20.1%).

## ETH: 200 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | -0.00 | -0.01 | -0.01 | -0.00 | 0.00 | 0.15 | 0.39 | 0.30 | 0.04 | 0.01 | 0.01 | Kalshi first by 1s |
| bitstamp | -0.00 | -0.01 | -0.01 | -0.00 | -0.00 | 0.04 | 0.46 | 0.29 | 0.07 | 0.02 | 0.01 | Kalshi first by 1s |
| index_est | -0.00 | -0.01 | -0.01 | -0.00 | 0.00 | 0.11 | 0.51 | 0.36 | 0.07 | 0.02 | 0.01 | Kalshi first by 1s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +1.0, +1.0, +0.9, +0.9, +0.8, +0.9 (2158 jumps)
- bitstamp: +0.2, +0.1, -0.0, -0.1, -0.1, -0.1 (2076 jumps)
- index_est: +0.6, +0.5, +0.3, +0.2, +0.2, +0.2 (1874 jumps)

When Kalshi moves 3+ cents in a second (7577 times), Coinbase's move that way, in normal one-second moves: -0.1 in the 5 seconds before, +0.4 in the same second, +1.9 in the 5 seconds after.

Catch-up rule replayed: 197 bets, 97 won, -$60.25 (-3.0%).

## SOL: 200 windows

Match between Kalshi's move and the coin's move (0 none, 1 perfect), by how many seconds the coin came after (+) or before (-) Kalshi:

| | -5s | -4s | -3s | -2s | -1s | same | +1s | +2s | +3s | +4s | +5s | strongest |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coinbase | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.13 | 0.35 | 0.27 | 0.04 | 0.02 | 0.01 | Kalshi first by 1s |
| bitstamp | -0.00 | 0.00 | -0.00 | 0.00 | 0.00 | 0.04 | 0.47 | 0.30 | 0.07 | 0.03 | 0.01 | Kalshi first by 1s |
| index_est | 0.00 | 0.00 | -0.00 | 0.00 | 0.00 | 0.11 | 0.50 | 0.35 | 0.07 | 0.03 | 0.01 | Kalshi first by 1s |

Cents Kalshi has moved after a big one-second coin move (the same second, then 1, 2, 3, 5 and 10 seconds on):

- coinbase: +1.0, +1.0, +1.0, +0.9, +0.9, +1.0 (2274 jumps)
- bitstamp: +0.2, +0.2, +0.3, +0.2, +0.2, +0.3 (2377 jumps)
- index_est: +0.6, +0.6, +0.5, +0.5, +0.5, +0.6 (2095 jumps)

When Kalshi moves 3+ cents in a second (8005 times), Coinbase's move that way, in normal one-second moves: +0.0 in the 5 seconds before, +0.3 in the same second, +1.8 in the 5 seconds after.

Catch-up rule replayed: 197 bets, 92 won, -$123.59 (-6.2%).

All coins, catch-up replay: 594 bets, 274 won, -$589.64 (-9.8%), t -2.0 counting each window once. Gain 15 seconds later, after fees: -1.9 cents, t -7.3. A replay on slow prices, not the live test.
