# 15-minute NEAR model bot: PAPER results

Last good check 2027-01-01T16:04 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 32 | 21 (66%) | 63% | $41.59 (+12.9%) |
| missed | 28 | 20 (71%) | 56% | $150.19 (+52.9%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1522 checks (lower is better): model 0.1198, Kalshi's price 0.1195.

Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that.

## The learner (it makes the bets on this coin)

Average miss on the same 1477 checks: learner 0.1193, formula 0.1209, Kalshi's price 0.1207.

These accuracy numbers are information only. The bets are what is judged.
