# 15-minute NEAR model bot: PAPER results

Last good check 2026-12-31T01:04 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 12 | 9 (75%) | 69% | $20.38 (+16.9%) |
| missed | 9 | 6 (67%) | 49% | $42.35 (+46.2%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 544 checks (lower is better): model 0.1306, Kalshi's price 0.1267.

Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that.

## The learner (it makes the bets on this coin)

Average miss on the same 527 checks: learner 0.1256, formula 0.1289, Kalshi's price 0.1261.

These accuracy numbers are information only. The bets are what is judged.
