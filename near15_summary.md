# 15-minute NEAR model bot: PAPER results

Last good check 2026-12-31T23:34 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 26 | 18 (69%) | 64% | $50.16 (+19.2%) |
| missed | 21 | 16 (76%) | 57% | $103.23 (+48.5%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1089 checks (lower is better): model 0.1225, Kalshi's price 0.1216.

Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that.

## The learner (it makes the bets on this coin)

Average miss on the same 1055 checks: learner 0.1207, formula 0.1231, Kalshi's price 0.1224.

These accuracy numbers are information only. The bets are what is judged.
