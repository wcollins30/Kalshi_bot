# 15-minute NEAR model bot: PAPER results

Last good check 2027-01-02T00:34 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 36 | 24 (67%) | 61% | $185.01 (+50.8%) |
| missed | 31 | 22 (71%) | 56% | $166.75 (+53.1%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1748 checks (lower is better): model 0.1198, Kalshi's price 0.1193.

Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that.

## The learner (it makes the bets on this coin)

Average miss on the same 1695 checks: learner 0.1195, formula 0.1212, Kalshi's price 0.1209.

These accuracy numbers are information only. The bets are what is judged.
