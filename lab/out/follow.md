# "Wait five minutes, follow a big move" on our data

Run 2026-12-30 03:05 UTC. Past prices only; the running bots were not touched.

## Bitcoin (checks our copy; not a fair test)

| Version | Bets (share of markets) | Won | Average price | Profit | t by day |
|---|---|---|---|---|---|
| displayed ask | 1501 (17%) | 90.5% | 87.8c | $316 (+2.2%) | +2.6 |
| 1c worse | 1501 (17%) | 90.5% | 88.8c | $161 (+1.1%) | +1.3 |
| 2c worse | 1495 (17%) | 90.5% | 89.8c | $10 (+0.1%) | +0.1 |
| one minute late | 1501 (17%) | 90.5% | 88.0c | $303 (+2.1%) | +2.5 |
| smaller moves too (0.75) | 2490 (29%) | 86.7% | 85.1c | $205 (+0.9%) | +1.0 |
| bigger moves only (1.25) | 891 (10%) | 92.5% | 90.0c | $169 (+2.0%) | +2.0 |

## ETH

| Version | Bets (share of markets) | Won | Average price | Profit | t by day |
|---|---|---|---|---|---|
| displayed ask | 533 (16%) | 90.6% | 90.0c | $7 (+0.1%) | +0.1 |
| 1c worse | 533 (16%) | 90.6% | 91.0c | -$48 (-0.9%) | -0.7 |
| 2c worse | 522 (16%) | 90.4% | 91.8c | -$101 (-2.0%) | -1.5 |
| one minute late | 530 (16%) | 90.6% | 89.5c | $41 (+0.8%) | +0.6 |
| smaller moves too (0.75) | 928 (28%) | 87.0% | 86.9c | -$77 (-0.9%) | -0.7 |
| bigger moves only (1.25) | 312 (9%) | 91.0% | 92.1c | -$51 (-1.7%) | -0.9 |

## SOL

| Version | Bets (share of markets) | Won | Average price | Profit | t by day |
|---|---|---|---|---|---|
| displayed ask | 551 (17%) | 92.6% | 89.8c | $118 (+2.2%) | +1.6 |
| 1c worse | 551 (17%) | 92.6% | 90.8c | $66 (+1.3%) | +0.9 |
| 2c worse | 540 (16%) | 92.4% | 91.6c | $10 (+0.2%) | +0.1 |
| one minute late | 549 (16%) | 92.5% | 89.6c | $133 (+2.5%) | +1.8 |
| smaller moves too (0.75) | 969 (29%) | 88.4% | 86.8c | $72 (+0.8%) | +0.6 |
| bigger moves only (1.25) | 297 (9%) | 94.6% | 92.4c | $50 (+1.8%) | +1.1 |

## ETH and SOL together (the test)

| Version | Bets (share of markets) | Won | Average price | Profit | t by day |
|---|---|---|---|---|---|
| displayed ask | 1084 (16%) | 91.6% | 89.9c | $124 (+1.2%) | +1.1 |
| 1c worse | 1084 (16%) | 91.6% | 90.9c | $18 (+0.2%) | +0.2 |
| 2c worse | 1062 (16%) | 91.4% | 91.7c | -$91 (-0.9%) | -0.8 |
| one minute late | 1079 (16%) | 91.6% | 89.6c | $174 (+1.7%) | +1.6 |
| smaller moves too (0.75) | 1897 (28%) | 87.7% | 86.8c | -$5 (-0.0%) | -0.0 |
| bigger moves only (1.25) | 609 (9%) | 92.8% | 92.3c | -$1 (-0.0%) | -0.0 |

**Verdict: NOT PASSED.** ETH and SOL together, 1 cent worse: $18, t +0.2. Needed: a profit with t of 2 or more.
