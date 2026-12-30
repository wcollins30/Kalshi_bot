# Quiet coins, and the opening minute

Run 2026-12-30 03:33 UTC. Past prices only; the running bots were not touched.

## A. Quiet coins: our learner against Kalshi's price

| Coin | Windows | Our miss | Kalshi's miss | Ours better by | t |
|---|---|---|---|---|---|
| XRP | 1,703 | 0.11917 | 0.11575 | -2.96% | -4.4 |
| DOGE | 1,703 | 0.13025 | 0.12529 | -3.96% | -3.4 |
| BNB | 1,703 | 0.13022 | 0.11688 | -11.41% | -7.7 |
| HYPE | 1,703 | 0.12246 | 0.11958 | -2.41% | -2.8 |
| NEAR | 1,744 | 0.12280 | 0.12052 | -1.89% | -2.1 |
| ZEC | 1,744 | 0.12180 | 0.12012 | -1.39% | -1.9 |

| Paying 1 cent more | Bets | Won | Profit | t by day |
|---|---|---|---|---|
| XRP | 815 | 44% | -$719 (-8.7%) | -2.2 |
| DOGE | 1219 | 47% | $677 (+5.5%) | +1.2 |
| BNB | 1365 | 41% | -$655 (-4.7%) | -1.1 |
| HYPE | 1017 | 45% | -$352 (-3.4%) | -0.8 |
| NEAR | 1018 | 47% | $717 (+6.9%) | +1.4 |
| ZEC | 876 | 47% | -$42 (-0.5%) | -0.1 |
| **Together (the test)** | 6310 | 45% | -$375 (-0.6%) | -0.3 |
| Together at the saved ask | 6310 | 45% | $1,771 (+2.8%) | +1.3 |

**Verdict: NOT PASSED.** 6310 bets, -$375 paying 1 cent more, t -0.3. Needed: 100+ bets and a profit with t of 2.5 or more.

## B. The opening call: Kalshi's odds one minute in, nudged by what came before

| Coin | Windows | Our miss | Kalshi's miss | Ours better by | t |
|---|---|---|---|---|---|
| ETH | 1,567 | 0.23383 | 0.23384 | +0.00% | +0.0 |
| SOL | 1,567 | 0.22802 | 0.22861 | +0.26% | +1.1 |

| Paying 1 cent more | Bets | Won | Profit | t by day |
|---|---|---|---|---|
| ETH | 104 | 53% | -$46 (-4.4%) | -0.6 |
| SOL | 106 | 61% | $210 (+19.7%) | +1.8 |
| **Together (the test)** | 210 | 57% | $164 (+7.8%) | +1.1 |
| Together at the saved ask | 210 | 57% | $221 (+10.4%) | +1.5 |

**Verdict: NOT PASSED.** 210 bets, $164 paying 1 cent more, t +1.1. Needed: 100+ bets and a profit with t of 2.5 or more.

Head start by size (ETH and SOL, unseen days): does the side with the head start win more than Kalshi's price says?

| Head start | Windows | Kalshi's price for that side | Won |
|---|---|---|---|
| small | 1,931 | 52.4% | 50.3% |
| medium | 1,029 | 56.7% | 55.5% |
| big | 174 | 59.4% | 55.7% |

Weights (lean, last 15, 60, 240 minutes, Bitcoin's last 15, time of day): ETH: -0.034 -0.035 -0.033 -0.027 -0.048 0.035 0.037; SOL: -0.021 -0.039 -0.060 -0.010 -0.043 0.007 0.020

Limits: one saved quote a minute; targets estimated from Coinbase; quiet coins have minutes with no Coinbase trades, where the last price is carried forward.
