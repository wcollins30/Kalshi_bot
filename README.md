# Kalshi paper bot

Paper-trading research on Kalshi weather (and later Bitcoin) markets. **No real orders, no API keys, public data only.**

## Weather backtest

`backtest/weather_backtest.py` replays past Kalshi daily-high markets:

1. Forecast the day's high from weather-model runs made ~24 hours earlier (Open-Meteo previous-runs API).
2. Correct bias and spread using that station's own recent forecast errors (only past days).
3. Convert to a probability for each Kalshi bracket.
4. Compare with Kalshi's ask at the decision time (hourly candles) and paper-buy when the edge beats the fee plus a margin.
5. Score against the market's actual result.

Runs on GitHub Actions (`Actions` tab -> `Weather backtest` -> `Run workflow`), and automatically when the script changes. Results are committed to `backtest/results/<city>/summary.md`.

Data sources: Kalshi public market data, Open-Meteo, NOAA ACIS (official daily highs).
