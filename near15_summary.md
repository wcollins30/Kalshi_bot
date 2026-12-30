# 15-minute NEAR model bot: PAPER results

Last good check 2026-12-30T15:04 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 6 | 5 (83%) | 75% | $16.75 (+27.8%) |
| missed | 5 | 3 (60%) | 45% | $17.72 (+34.6%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 275 checks (lower is better): model 0.1204, Kalshi's price 0.1166.

Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that.

## The learner (it makes the bets on this coin)

Average miss on the same 267 checks: learner 0.1155, formula 0.1196, Kalshi's price 0.1169.

These accuracy numbers are information only. The bets are what is judged.
