# 15-minute NEAR model bot: PAPER results

Last good check 2027-01-01T21:04 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 34 | 23 (68%) | 61% | $194.52 (+56.6%) |
| missed | 30 | 21 (70%) | 55% | $164.49 (+54.0%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1654 checks (lower is better): model 0.1185, Kalshi's price 0.1184.

Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that.

## The learner (it makes the bets on this coin)

Average miss on the same 1605 checks: learner 0.1182, formula 0.1197, Kalshi's price 0.1197.

These accuracy numbers are information only. The bets are what is judged.
