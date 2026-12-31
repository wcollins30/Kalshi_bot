# 15-minute NEAR model bot: PAPER results

Last good check 2026-12-31T10:34 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 18 | 13 (72%) | 71% | $28.53 (+15.8%) |
| missed | 13 | 10 (77%) | 56% | $68.21 (+51.8%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 749 checks (lower is better): model 0.1280, Kalshi's price 0.1270.

Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that.

## The learner (it makes the bets on this coin)

Average miss on the same 725 checks: learner 0.1256, formula 0.1275, Kalshi's price 0.1267.

These accuracy numbers are information only. The bets are what is judged.
