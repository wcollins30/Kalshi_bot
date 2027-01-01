# 15-minute NEAR model bot: PAPER results

Last good check 2027-01-01T19:04 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 33 | 22 (67%) | 62% | $139.01 (+41.7%) |
| missed | 29 | 20 (69%) | 56% | $139.79 (+47.5%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1601 checks (lower is better): model 0.1187, Kalshi's price 0.1184.

Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that.

## The learner (it makes the bets on this coin)

Average miss on the same 1554 checks: learner 0.1185, formula 0.1198, Kalshi's price 0.1197.

These accuracy numbers are information only. The bets are what is judged.
