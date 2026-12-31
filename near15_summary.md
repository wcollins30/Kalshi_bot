# 15-minute NEAR model bot: PAPER results

Last good check 2026-12-31T02:04 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 14 | 10 (71%) | 71% | $14.19 (+10.1%) |
| missed | 9 | 6 (67%) | 49% | $42.35 (+46.2%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 569 checks (lower is better): model 0.1294, Kalshi's price 0.1259.

Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that.

## The learner (it makes the bets on this coin)

Average miss on the same 552 checks: learner 0.1250, formula 0.1278, Kalshi's price 0.1253.

These accuracy numbers are information only. The bets are what is judged.
