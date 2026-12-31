# 15-minute NEAR model bot: PAPER results

Last good check 2026-12-31T03:34 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 15 | 11 (73%) | 73% | $15.32 (+10.2%) |
| missed | 10 | 7 (70%) | 50% | $51.13 (+50.2%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 611 checks (lower is better): model 0.1279, Kalshi's price 0.1251.

Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that.

## The learner (it makes the bets on this coin)

Average miss on the same 592 checks: learner 0.1242, formula 0.1267, Kalshi's price 0.1249.

These accuracy numbers are information only. The bets are what is judged.
