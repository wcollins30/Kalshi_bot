# Does a learner with no formula do better?

Run 2026-12-30 01:18 UTC on 180 days of past prices. Paper research only; the running bots were not touched.
Average miss: lower is better. t is counted by day; 2.5 or more counts as real. Only beating Kalshi's price is a pass.

## BTC: 10,173 unseen windows

| Learner | Average miss | Better than today's by | t | Really better? |
|---|---|---|---|---|
| today | 0.12878 | | | |
| free | 0.13086 | -1.62% | -9.2 | worse |
| free+formula | 0.12886 | -0.07% | -0.9 | no |

Against Kalshi's saved prices (4,610 unseen windows):

| Odds from | Average miss | Better than Kalshi by | t | PASS? | Paper bets | Profit |
|---|---|---|---|---|---|---|
| Kalshi's price | 0.11453 | | | | | |
| today | 0.11782 | -2.87% | -4.6 | worse | 2137 | $94 (+0.4%, t +0.1) |
| free | 0.11981 | -4.61% | -7.2 | worse | 2777 | -$1,591 (-5.7%, t -2.4) |
| free+formula | 0.11806 | -3.09% | -4.7 | worse | 2179 | -$568 (-2.6%, t -0.8) |
| free+kalshi | 0.11454 | -0.01% | -0.1 | no | 1 | -$10 (-100.0%, t +0.0) |

What each one leaned on most (share of the work, last step):

- free: lead 55%, ETH since open 18%, time left 10%, SOL since open 6%, ETH move 15 min 3%, choppiness 60 min 1%, move over 30 min 1%, SOL move 15 min 1% (rounds of trees per step: 434, 594, 650, 650, 441)
- free+formula: choppiness 1440 min 12%, hour 10%, move over 30 min 9%, ETH choppiness 60 min 6%, lead 5%, ETH move 15 min 5%, ETH since open 4%, move over 1440 min 3% (rounds of trees per step: 62, 173, 4, 52, 41)
- free+kalshi: choppiness 1440 min 8%, hour 7%, move over 240 min 5%, move over 1440 min 5%, day of week 5%, choppiness 240 min 5%, SOL move 60 min 5%, choppiness 60 min 3% (rounds of trees per step: 27, 12, 2, 104)

## ETH: 10,173 unseen windows

| Learner | Average miss | Better than today's by | t | Really better? |
|---|---|---|---|---|
| today | 0.12169 | | | |
| free | 0.12295 | -1.03% | -4.8 | worse |
| free+formula | 0.12166 | +0.03% | +0.5 | no |

Against Kalshi's saved prices (1,936 unseen windows):

| Odds from | Average miss | Better than Kalshi by | t | PASS? | Paper bets | Profit |
|---|---|---|---|---|---|---|
| Kalshi's price | 0.12009 | | | | | |
| today | 0.12279 | -2.25% | -3.6 | worse | 910 | $66 (+0.7%, t +0.2) |
| free | 0.12439 | -3.57% | -5.1 | worse | 1274 | -$226 (-1.8%, t -0.4) |
| free+formula | 0.12296 | -2.39% | -3.8 | worse | 954 | -$149 (-1.5%, t -0.4) |
| free+kalshi | 0.12018 | -0.07% | -1.2 | no | 0 | $0 (+0.0%, t +0.0) |

What each one leaned on most (share of the work, last step):

- free: lead 55%, BTC since open 17%, time left 10%, SOL since open 8%, BTC move 15 min 3%, SOL move 15 min 1%, BTC choppiness 60 min 1%, move over 30 min 1% (rounds of trees per step: 481, 653, 547, 550, 380)
- free+formula: choppiness 1440 min 11%, BTC move 15 min 9%, move over 1440 min 6%, choppiness 240 min 6%, BTC choppiness 60 min 5%, lead 5%, move over 240 min 5%, volume 60 min 5% (rounds of trees per step: 0, 50, 0, 41, 59)
- free+kalshi: changed nothing (rounds of trees per step: 42, 11, 18, 0, 0)

## SOL: 10,172 unseen windows

| Learner | Average miss | Better than today's by | t | Really better? |
|---|---|---|---|---|
| today | 0.12250 | | | |
| free | 0.12388 | -1.13% | -5.1 | worse |
| free+formula | 0.12268 | -0.14% | -1.3 | no |

Against Kalshi's saved prices (1,936 unseen windows):

| Odds from | Average miss | Better than Kalshi by | t | PASS? | Paper bets | Profit |
|---|---|---|---|---|---|---|
| Kalshi's price | 0.11741 | | | | | |
| today | 0.12117 | -3.20% | -4.4 | worse | 911 | $2 (+0.0%, t +0.0) |
| free | 0.12134 | -3.34% | -3.7 | worse | 1331 | $707 (+5.3%, t +1.4) |
| free+formula | 0.12133 | -3.34% | -4.5 | worse | 954 | $68 (+0.7%, t +0.1) |
| free+kalshi | 0.11746 | -0.04% | -0.2 | no | 156 | $58 (+3.7%, t +0.6) |

What each one leaned on most (share of the work, last step):

- free: lead 59%, ETH since open 13%, time left 10%, BTC since open 7%, ETH move 15 min 2%, move over 30 min 2%, BTC move 15 min 1%, choppiness 240 min 1% (rounds of trees per step: 814, 547, 596, 891, 460)
- free+formula: ETH since open 10%, BTC choppiness 60 min 8%, ETH move 60 min 8%, day of week 7%, ETH move 15 min 6%, move over 1440 min 6%, choppiness 1440 min 6%, choppiness 15 min 5% (rounds of trees per step: 285, 47, 4, 149, 17)
- free+kalshi: choppiness 60 min 13%, BTC move 15 min 10%, ETH choppiness 60 min 10%, ETH move 15 min 9%, lead 8%, move over 1440 min 6%, choppiness 240 min 6%, hour 5% (rounds of trees per step: 261, 80, 72, 102, 7)

Limits: saved quotes are one per minute and assume a $10 bet fills at the ask. Strikes are estimated from Coinbase, except that Kalshi's real results are used wherever quotes exist.
