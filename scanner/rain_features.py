"""Forecast features for the rain model, shared by the backtest and the live paper trader so both see the same inputs.

Source: Open-Meteo Previous Runs API, the "_previous_day1" values = what each model said one day earlier.
For a market on day D, the backtest and the live trader both use the forecast issued the day before D
(no peeking at newer runs). Features per local day: for each model, log1p(total rain mm) and hours with
0.1 mm+; for best_match also the max and mean hourly chance of rain."""
import math, time
import pandas as pd, requests

URL = "https://previous-runs-api.open-meteo.com/v1/forecast"
MODELS = ["best_match", "gfs_seamless", "ecmwf_ifs025", "icon_seamless", "gem_seamless"]


def _get(params, tries=3):
    for k in range(tries):
        try:
            j = requests.get(URL, params=params, timeout=60).json()
            if "hourly" in j: return j
            return None  # API said no (e.g. variable not offered for this model)
        except Exception:
            time.sleep(3 * (k + 1))
    return None


def daily_features(lat, lon, start, end):
    """DataFrame indexed by local date with one column per feature (NaN where a model had no data)."""
    base = dict(latitude=lat, longitude=lon, timezone="auto", start_date=str(start), end_date=str(end))
    out = None
    for m in MODELS:
        hourly = "precipitation_previous_day1" + (",precipitation_probability_previous_day1" if m == "best_match" else "")
        j = _get(dict(base, hourly=hourly, models=m))
        if not j and m == "best_match":
            j = _get(dict(base, hourly="precipitation_previous_day1", models=m))
        if not j: continue
        h = pd.DataFrame(j["hourly"]); h["day"] = pd.to_datetime(h.time).dt.date.astype(str)
        g = h.groupby("day")
        f = pd.DataFrame({f"{m}_mm": g["precipitation_previous_day1"].sum(min_count=1).map(lambda v: math.log1p(v) if pd.notna(v) else v),
                          f"{m}_wet": g["precipitation_previous_day1"].apply(lambda s: (s >= 0.1).sum() if s.notna().any() else float("nan"))})
        if "precipitation_probability_previous_day1" in h:
            f[f"{m}_pop_max"] = g["precipitation_probability_previous_day1"].max() / 100
            f[f"{m}_pop_mean"] = g["precipitation_probability_previous_day1"].mean() / 100
        out = f if out is None else out.join(f, how="outer")
        time.sleep(0.5)
    return out if out is not None else pd.DataFrame()


def predict(model, feats):
    """Logistic model from rain_model.json -> chance of rain (0-1), or None if too few inputs are present."""
    z, have = model["intercept"], 0
    for name, w, mu, sd in zip(model["features"], model["coef"], model["mean"], model["std"]):
        v = feats.get(name)
        if v is None or (isinstance(v, float) and math.isnan(v)): v = mu
        else: have += 1
        z += w * (v - mu) / (sd or 1)
    if have < model.get("min_features", 4): return None
    return 1 / (1 + math.exp(-z))
