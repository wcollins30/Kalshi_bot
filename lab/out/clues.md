# Do new clues help the 15-minute learners?

Run 2026-12-29 21:27 UTC on 180 days of past prices. Paper research only; the running bots were not touched.
Average miss: lower is better. t compares each version with the one named, counted by day; 2.5 or more counts as real help.

## BTC: 10,253 unseen windows

| Version | Average miss | Better than base by | t | Helps? |
|---|---|---|---|---|
| base | 0.12885 | | | |
| +volume | 0.12882 | +0.03% | +1.1 | no |

Against Kalshi's saved prices (4,670 unseen windows):

| Odds from | Average miss | Better than Kalshi by | t | Beats Kalshi? | Paper bets | Profit |
|---|---|---|---|---|---|---|
| Kalshi's price | 0.11464 | | | | | |
| base | 0.11799 | -2.92% | -4.7 | worse | 2161 | $69 (+0.3%, t +0.1) |
| kalshi-first | 0.11462 | +0.02% | +0.3 | no | 5 | $14 (+27.4%, t +0.0) |

Final odds weights: base: -0.052 1.005 0.015 -0.005 -0.141; +volume: -0.052 1.024 0.013 -0.014 -0.136 0.049 -0.016; kalshi-first: -0.038 0.090 0.002 0.059 -0.025 0.894

## ETH: 10,253 unseen windows

| Version | Average miss | Better than base by | t | Helps? |
|---|---|---|---|---|
| base | 0.12187 | | | |
| +bitcoin | 0.12184 | +0.02% | +0.5 | no |
| +volume | 0.12191 | -0.03% | -1.2 | no |
| +both | 0.12188 | -0.01% | -0.3 | no |

Against Kalshi's saved prices (1,956 unseen windows):

| Odds from | Average miss | Better than Kalshi by | t | Beats Kalshi? | Paper bets | Profit |
|---|---|---|---|---|---|---|
| Kalshi's price | 0.12039 | | | | | |
| base | 0.12309 | -2.24% | -3.6 | worse | 922 | $54 (+0.6%, t +0.1) |
| kalshi-first | 0.12004 | +0.29% | +1.2 | no | 62 | $15 (+2.4%, t +0.2) |

Final odds weights: base: -0.032 1.092 -0.015 -0.029 -0.154; +bitcoin: -0.033 1.110 -0.025 -0.016 -0.152 0.015 0.000 -0.058; +volume: -0.033 1.109 -0.016 -0.034 -0.151 0.046 -0.008; +both: -0.033 1.128 -0.025 -0.022 -0.148 0.014 0.001 -0.060 0.049 -0.008; kalshi-first: -0.106 0.084 0.018 0.073 -0.065 -0.009 -0.010 -0.118 0.984

## SOL: 10,252 unseen windows

| Version | Average miss | Better than base by | t | Helps? |
|---|---|---|---|---|
| base | 0.12247 | | | |
| +bitcoin | 0.12237 | +0.08% | +2.1 | no |
| +volume | 0.12245 | +0.01% | +0.5 | no |
| +both | 0.12235 | +0.10% | +2.1 | no |

Against Kalshi's saved prices (1,956 unseen windows):

| Odds from | Average miss | Better than Kalshi by | t | Beats Kalshi? | Paper bets | Profit |
|---|---|---|---|---|---|---|
| Kalshi's price | 0.11753 | | | | | |
| base | 0.12124 | -3.15% | -4.4 | worse | 925 | $-43 (-0.5%, t -0.1) |
| kalshi-first | 0.11780 | -0.23% | -0.7 | no | 175 | $-81 (-4.6%, t -0.7) |

Final odds weights: base: -0.006 1.081 -0.023 -0.029 -0.105; +bitcoin: -0.006 1.107 -0.043 0.001 -0.102 0.030 -0.016 -0.092; +volume: -0.006 1.085 -0.025 -0.024 -0.100 0.018 0.016; +both: -0.007 1.113 -0.046 0.007 -0.097 0.032 -0.017 -0.093 0.021 0.017; kalshi-first: -0.027 0.012 -0.004 0.092 -0.006 -0.012 -0.143 -0.025 1.060

Order of odds weights: lean, lead, last 1, 5, 15 minutes; then Bitcoin's last 1 and 5 minutes and its move since the window opened; then volume with lead and with direction; Kalshi's odds last.
Limits: saved quotes are one per minute and assume a $10 bet fills at the ask. Strikes are estimated from Coinbase, except that Kalshi's real results are used wherever quotes exist.
