# Review, December 31, 2026: every input and setting, plus the rest of Dec 30

All paper. Full tables: lab/out/knobs.md. No running bot was changed. (The older review list is in the Situation Room project, claude/kalshi-review-dec31.md.)

## What was tried
42,336 rules on past prices, 1c worse than the offer, after fees. Each had to work on the search days (t 2.5+), then again on later days it never saw (t 2+). The same rules were replayed 40 times with made-up results to see what luck alone gives.

| | Tried | Had enough bets | Survived | Luck, high end |
|---|---|---|---|---|
| Every input, 12 kinds of market (Aug-Nov) | 8,352 | 6,575 | 0 | - |
| Coin bots: whose odds, with or against, edge, gap, price, minutes left (9 coins) | 14,784 | 10,037 | 3 | 0 |
| Rain: side, price, gap, hours before, volume, region | 19,200 | 4,116 | 9 | 2 |

## What survived
1. **Quiet coins, big disagreements only.** XRP, DOGE, BNB, HYPE, NEAR, ZEC; the learner's odds 15+ points better than Kalshi's, gap 5c or less. Search +22.3% (2,174 bets, t 4.6), later days +9.8% (1,720 bets, t 2.2). The 3 survivors are versions of this one idea.
   Doubts: coins move together, so the luck line is a little too kind; a 15-point gap on a thin market is often an old price nobody can really get; the same coins at 5+ points already failed once (round 3).
2. **"No rain" bets, mostly 90c and up or in the South.** All 9 survivors are "no rain". Extra check on Dec 4-28, which the sweep never used: 1c "no rain" in the South LOST, 36 bets, 30 won, -$14.12 (-4.0%). Do not build it.

## What it says about today's settings
- BTC, ETH, SOL bots (formula, 5+ points): lost on both halves, -5.9% (5,225 bets) and -3.3% (2,814). No setting for these three survived.
- NEAR bot: +14.3% (900) and +2.9% (849, t 0.6). Weakening, not dead.
- Favorites 70-98c on all kinds of markets: -3.2% and -2.7% on 24,378 bets. Only rain, gas and a few others were ever worth it.
- No-rain bot's rule: +3.0% (353), +2.0% (173), and -0.4% on Dec 4-28 (101 bets, 90 won). The edge looks like it is fading.

## Other results from Dec 30
- Catfish 1: NOT PASSED, December -$931.41 on 1,093 bets (-8.6%), t -2.3 (lab/out/trader.md). More data: does not clearly help (lab/out/more_data.md). Catfish 2 needs a "don't bet" choice. Hold the $99.
- Kacdata free check: did not pass one of four marks (2.9% impossible books, nearly all one football game); 12 coin markets perfect. About 524 free downloads left (lab/out/kacdata.md).
- New on the server: rain-now bot (verdict at 60 bets or Jun 30) and Kalshi vs Polymarket US gap watcher (verdict after 14 full days, $17 a day). No-rain rule: norain/RULE.md.

## To decide
1. Quiet coins at 15+ points: build a watch-only paper bot in January? Claude's vote: yes, it is the only new lead. It must check that the price is still there a second later, with its rule written first.
2. BTC, ETH, SOL bots: let them reach 500 bets as agreed (a few days away), then follow the rule. Claude's vote: yes, don't cut them early.
3. No-rain: keep to the 300 and 500 bet rule. Claude's vote: yes, no real money on it before then.
4. Space out the bots' lookups at the quarter hour (429 refusals).
5. Can Kalshi's prices stay in a public repo? Their developer terms restrict storing and sharing them.
6. January shutoffs already set: diesel, daily national gas, Trump approval, Polymarket favorites.
