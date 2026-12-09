"""Rain forecasts for the Kalshi KXRAIN cities (data only; never changes a bet).

Each KXRAIN market settles on one NWS climate report (CLIxxx), so we forecast at that station.
  - Open-Meteo (best_match): max hourly chance of rain and total rain (mm) for the local day.
  - NWS api.weather.gov (nws_pop): highest chance of rain in the 12h forecast periods that start on that day.
    Known flaw (found Dec 9): the night period runs 6pm-6am, so it mostly covers the NEXT day, and the
    midnight-6am hours of the day itself are missed. Kept as-is so older rows stay comparable.
  - NWS hourly (nws_hr_pop, added Dec 9): highest hourly chance of rain within the local calendar day
    (midnight-midnight), matching how the market settles. Use this one going forward.
Every call is wrapped so a failed lookup returns blanks instead of breaking the paper trader."""
import datetime as dt, re
import requests

# city code in the ticker -> (CLI station, lat, lon)
STATIONS = {
    "ABQ": ("ABQ", 35.042, -106.609), "ATL": ("ATL", 33.630, -84.442), "AUS": ("AUS", 30.183, -97.680),
    "BOS": ("BOS", 42.361, -71.010), "CHI": ("ORD", 41.979, -87.905), "CLE": ("CLE", 41.405, -81.853),
    "CLL": ("CLL", 30.589, -96.364), "CMH": ("CMH", 39.998, -82.892), "DAL": ("DFW", 32.898, -97.019),
    "DC": ("DCA", 38.851, -77.040), "DEN": ("DEN", 39.847, -104.656), "DTW": ("DTW", 42.231, -83.331),
    "EWR": ("EWR", 40.683, -74.169), "HOU": ("HOU", 29.645, -95.279), "IND": ("IND", 39.717, -86.294),
    "LAX": ("LAX", 33.938, -118.389), "LEX": ("LEX", 38.037, -84.606), "LV": ("LAS", 36.080, -115.152),
    "MIA": ("MIA", 25.788, -80.317), "MIN": ("MSP", 44.883, -93.229), "MKE": ("MKE", 42.955, -87.904),
    "NOLA": ("MSY", 29.993, -90.251), "NYC": ("NYC", 40.779, -73.969), "OKC": ("OKC", 35.389, -97.600),
    "ORL": ("MCO", 28.418, -81.324), "PHIL": ("PHL", 39.872, -75.241), "PHX": ("PHX", 33.434, -112.012),
    "PIT": ("PIT", 40.492, -80.233), "PVD": ("PVD", 41.724, -71.428), "SAN": ("SAN", 32.734, -117.183),
    "SATX": ("SAT", 29.534, -98.470), "SDF": ("SDF", 38.174, -85.736), "SEA": ("SEA", 47.449, -122.309),
    "SFO": ("SFO", 37.619, -122.375), "SGF": ("SGF", 37.245, -93.389), "STL": ("STL", 38.749, -90.374),
    "TPA": ("TPA", 27.962, -82.540), "TTN": ("TTN", 40.277, -74.816), "WPB": ("PBI", 26.683, -80.096),
}
UA = {"User-Agent": "kalshi-paper-bot (github.com/wcollins30/Kalshi_bot)"}
_nws_url = {}
_nws_hr_url = {}


def parse_ticker(ticker):
    """KXRAIN-26DEC04-NYC -> ('NYC', date(2026, 12, 4)); None if it doesn't parse."""
    m = re.match(r"KXRAIN-(\d\d)([A-Z]{3})(\d\d)-([A-Z]+)$", ticker or "")
    if not m: return None
    try: day = dt.datetime.strptime(f"20{m.group(1)}{m.group(2).title()}{m.group(3)}", "%Y%b%d").date()
    except ValueError: return None
    return m.group(4), day


def open_meteo(lat, lon, day):
    r = requests.get("https://api.open-meteo.com/v1/forecast", timeout=15, params=dict(
        latitude=lat, longitude=lon, timezone="auto", start_date=day.isoformat(), end_date=day.isoformat(),
        daily="precipitation_probability_max,precipitation_sum"))
    d = r.json()["daily"]
    return d["precipitation_probability_max"][0], d["precipitation_sum"][0]


def nws(lat, lon, day):
    key = (lat, lon)
    if key not in _nws_url:
        _nws_url[key] = requests.get(f"https://api.weather.gov/points/{lat},{lon}", headers=UA, timeout=15).json()["properties"]["forecast"]
    periods = requests.get(_nws_url[key], headers=UA, timeout=15).json()["properties"]["periods"]
    vals = [(p.get("probabilityOfPrecipitation") or {}).get("value") or 0 for p in periods if p["startTime"][:10] == day.isoformat()]
    return max(vals) if vals else None


def nws_hourly(lat, lon, day):
    key = (lat, lon)
    if key not in _nws_hr_url:
        _nws_hr_url[key] = requests.get(f"https://api.weather.gov/points/{lat},{lon}", headers=UA, timeout=15).json()["properties"]["forecastHourly"]
    periods = requests.get(_nws_hr_url[key], headers=UA, timeout=15).json()["properties"]["periods"]
    # startTime is local time with offset (e.g. 2026-12-09T14:00:00-06:00), so [:10] is the local date
    vals = [(p.get("probabilityOfPrecipitation") or {}).get("value") or 0 for p in periods if p["startTime"][:10] == day.isoformat()]
    return max(vals) if vals else None


def forecast(ticker):
    """{'fc_pop': %, 'fc_mm': mm, 'nws_pop': %, 'nws_hr_pop': %} for a KXRAIN ticker; blanks for anything that fails."""
    out = dict(fc_pop="", fc_mm="", nws_pop="", nws_hr_pop="")
    p = parse_ticker(ticker)
    if not p or p[0] not in STATIONS: return out
    _, lat, lon = STATIONS[p[0]]
    try:
        pop, mm = open_meteo(lat, lon, p[1]); out.update(fc_pop=pop if pop is not None else "", fc_mm=mm if mm is not None else "")
    except Exception: pass
    try:
        v = nws(lat, lon, p[1]); out["nws_pop"] = v if v is not None else ""
    except Exception: pass
    try:
        v = nws_hourly(lat, lon, p[1]); out["nws_hr_pop"] = v if v is not None else ""
    except Exception: pass
    return out


if __name__ == "__main__":
    import sys
    for t in sys.argv[1:]: print(t, forecast(t))
