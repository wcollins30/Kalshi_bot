# 15-minute NEAR model bot: PAPER results

Last good check 2027-01-02T10:35 UTC. Fake money, live prices, $10 per bet, fees included.

| | Settled | Won | Model expected | Profit |
|---|---|---|---|---|
| bet | 40 | 25 (62%) | 60% | $158.42 (+39.2%) |
| missed | 37 | 26 (70%) | 59% | $155.59 (+41.6%) |

"missed" = the price was gone a second later, so it does NOT count. It shows what we couldn't get.

## Is the model better than the market?

Average miss over 2009 checks (lower is better): model 0.1181, Kalshi's price 0.1179.

Rule set before the first bet: judge once, at 1,000 settled bets. Keep it only with a profit after fees and t >= 2 counted by day. Otherwise drop it. No tuning before that.

## The learner (it makes the bets on this coin)

Average miss on the same 1950 checks: learner 0.1179, formula 0.1193, Kalshi's price 0.1192.

These accuracy numbers are information only. The bets are what is judged.
