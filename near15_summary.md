# 15-minute NEAR model bot: PAPER results

Last good check 2027-01-02T08:05 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 38 | 24 (63%) | 59% | $164.01 (+42.6%) |
| missed | 35 | 24 (69%) | 57% | $150.83 (+42.5%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1945 checks (lower is better): model 0.1185, Kalshi's price 0.1182.

Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that.

## The learner (it makes the bets on this coin)

Average miss on the same 1886 checks: learner 0.1181, formula 0.1197, Kalshi's price 0.1195.

These accuracy numbers are information only. The bets are what is judged.
