# 15-minute NEAR model bot: PAPER results

Last good check 2026-12-30T21:34 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 9 | 7 (78%) | 73% | $13.80 (+15.3%) |
| missed | 7 | 4 (57%) | 49% | $10.75 (+15.1%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 445 checks (lower is better): model 0.1292, Kalshi's price 0.1249.

Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that.

## The learner (it makes the bets on this coin)

Average miss on the same 433 checks: learner 0.1227, formula 0.1263, Kalshi's price 0.1227.

These accuracy numbers are information only. The bets are what is judged.
