# Dead-bracket backtest: NYC (KXHIGHNY)

Run 2026-12-02T21:57Z. Paper only. Window 2025-12-02 to 2026-12-01.
Decision hours (local standard time): [12, 14, 16]. Floor = floor(max METAR so far) - 0. Buy only if price <= 0.98. $10 per trade, fee coef 0.07.

- Brackets already decided at decision time: 1379
- Of those still priced at or below 0.98 (tradeable): 0 on 0 days
- Median price paid: None
- Losses (floor was wrong): 0
- Money risked: $0.00, fees $0.00
- Profit after fees: $0.00 (0.00% per trade cycle)
- Average profit per trade: $0.000

## Losing trades

## Data log
```
=== NYC (KXHIGHNY) dead-bracket test, decision hours [12, 14, 16] LST, margin 0 ===
  /markets: 408 markets
  /historical/markets: 9664 markets
  events: 365
  ASOS readings: 10556
  check: days where official high < floor(max METAR): 2 of 365
  quote stats: {'no_quote': 0, 'empty_candle': 0, 'no_price': 0}
  price to buy the decided side, all hours: {'<0.90': 1, '0.90-0.95': 0, '0.95-0.98': 0, '0.98-0.99': 0, '>=0.99': 1378}
  same, first decision hour only: {'<0.90': 0, '0.90-0.95': 0, '0.95-0.98': 0, '0.98-0.99': 0, '>=0.99': 323}
```
