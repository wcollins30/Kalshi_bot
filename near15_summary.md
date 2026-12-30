# 15-minute NEAR model bot: PAPER results

Last good check 2026-12-30T16:04 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 7 | 6 (86%) | 77% | $19.36 (+27.8%) |
| missed | 6 | 4 (67%) | 51% | $21.05 (+34.5%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 300 checks (lower is better): model 0.1194, Kalshi's price 0.1156.

Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that.

## The learner (it makes the bets on this coin)

Average miss on the same 292 checks: learner 0.1142, formula 0.1186, Kalshi's price 0.1159.

These accuracy numbers are information only. The bets are what is judged.
