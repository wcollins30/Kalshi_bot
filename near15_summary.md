# 15-minute NEAR model bot: PAPER results

Last good check 2027-01-02T10:05 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 40 | 25 (62%) | 60% | $158.42 (+39.2%) |
| missed | 36 | 25 (69%) | 58% | $153.21 (+42.0%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1996 checks (lower is better): model 0.1175, Kalshi's price 0.1172.

Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that.

## The learner (it makes the bets on this coin)

Average miss on the same 1937 checks: learner 0.1170, formula 0.1186, Kalshi's price 0.1185.

These accuracy numbers are information only. The bets are what is judged.
