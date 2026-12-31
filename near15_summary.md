# 15-minute NEAR model bot: PAPER results

Last good check 2026-12-31T14:34 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 20 | 15 (75%) | 69% | $48.32 (+24.1%) |
| missed | 17 | 12 (71%) | 55% | $56.00 (+32.6%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 858 checks (lower is better): model 0.1252, Kalshi's price 0.1249.

Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that.

## The learner (it makes the bets on this coin)

Average miss on the same 831 checks: learner 0.1234, formula 0.1251, Kalshi's price 0.1249.

These accuracy numbers are information only. The bets are what is judged.
