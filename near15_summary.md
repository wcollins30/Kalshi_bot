# 15-minute NEAR model bot: PAPER results

Last good check 2026-12-31T16:04 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 22 | 16 (73%) | 68% | $42.14 (+19.1%) |
| missed | 19 | 14 (74%) | 58% | $61.91 (+32.2%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 897 checks (lower is better): model 0.1238, Kalshi's price 0.1233.

Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that.

## The learner (it makes the bets on this coin)

Average miss on the same 869 checks: learner 0.1216, formula 0.1238, Kalshi's price 0.1235.

These accuracy numbers are information only. The bets are what is judged.
