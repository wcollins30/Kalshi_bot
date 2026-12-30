# 15-minute NEAR model bot: PAPER results

Last good check 2026-12-30T08:34 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 0 | | | |
| missed | 3 | 1 (33%) | 36% | $-1.33 (-4.2%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 108 checks (lower is better): model 0.1109, Kalshi's price 0.1085.

Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that.

## The learner (it makes the bets on this coin)

Average miss on the same 105 checks: learner 0.1106, formula 0.1121, Kalshi's price 0.1105.

These accuracy numbers are information only. The bets are what is judged.
