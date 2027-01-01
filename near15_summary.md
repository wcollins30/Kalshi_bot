# 15-minute NEAR model bot: PAPER results

Last good check 2027-01-01T11:34 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 30 | 20 (67%) | 63% | $46.54 (+15.4%) |
| missed | 26 | 18 (69%) | 56% | $125.47 (+47.6%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 1407 checks (lower is better): model 0.1231, Kalshi's price 0.1231.

Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that.

## The learner (it makes the bets on this coin)

Average miss on the same 1365 checks: learner 0.1228, formula 0.1243, Kalshi's price 0.1244.

These accuracy numbers are information only. The bets are what is judged.
