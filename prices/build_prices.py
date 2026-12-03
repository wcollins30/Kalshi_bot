"""Daily OHLC for every NASDAQ/NYSE-listed common stock + benchmark ETFs (public market data only).
Universe: nasdaqtrader.com symbol directories. Prices: Yahoo via yfinance. Output: prices/ohlc.parquet
(columns: date, ticker, open, high, low, close, volume). Used by research scripts that run elsewhere."""
import io, os, sys, time
import pandas as pd, requests, yfinance as yf

H = os.path.dirname(os.path.abspath(__file__))
START = sys.argv[1] if len(sys.argv) > 1 else "2025-10-01"

def universe():
    out = set(["VTI", "SPY", "IWM", "QQQ", "IJH"])
    for url, sym_col in (("https://www.nasdaqtrader.com/dynamic/SymDir/nasdaqlisted.txt", "Symbol"),
                         ("https://www.nasdaqtrader.com/dynamic/SymDir/otherlisted.txt", "ACT Symbol")):
        txt = requests.get(url, timeout=60, headers={"User-Agent": "Mozilla/5.0"}).text
        df = pd.read_csv(io.StringIO(txt), sep="|")
        df = df[df[sym_col].notna() & ~df[sym_col].astype(str).str.startswith("File Creation")]
        df = df[(df.get("Test Issue", "N") == "N") & (df["ETF"] == "N")]
        name = df["Security Name"].astype(str).str.lower()
        bad = name.str.contains("warrant|right|unit|preferred|depositary share|notes due|% ") & ~name.str.contains("common|ordinary|class a|class b")
        df = df[~bad]
        for s in df[sym_col].astype(str):
            if s.isalpha() or ("." in s and len(s) <= 6):
                out.add(s.replace(".", "-"))
    return sorted(out)

def main():
    tick = universe()
    print(f"universe: {len(tick)} tickers", flush=True)
    frames, done = [], set()

    def fetch(batch):
        try:
            d = yf.download(batch, start=START, auto_adjust=True, progress=False, group_by="ticker", threads=False)
        except Exception as e:
            print("batch error", str(e)[:120]); return
        for t in batch:
            try:
                x = d[t].dropna(how="all") if len(batch) > 1 else d.dropna(how="all")
            except KeyError:
                continue
            if isinstance(x.columns, pd.MultiIndex):
                x.columns = x.columns.get_level_values(-1)
            if x.empty: continue
            x = x.reset_index().rename(columns=str.lower)
            x["ticker"] = t
            frames.append(x[["date", "ticker", "open", "high", "low", "close", "volume"]])
            done.add(t)

    todo = tick
    for rnd in range(5):
        print(f"pass {rnd + 1}: {len(todo)} tickers to fetch", flush=True)
        for i in range(0, len(todo), 80):
            fetch(todo[i:i + 80])
            time.sleep(4)
            if i % 800 == 0: print(f"  {i}/{len(todo)}, have {len(done)}", flush=True)
        todo = [t for t in tick if t not in done]
        if not todo: break
        time.sleep(90)
    print(f"missing after retries: {len(todo)}", flush=True)
    df = pd.concat(frames)
    for c in ("open", "high", "low", "close"): df[c] = df[c].astype("float32")
    df["volume"] = df["volume"].fillna(0).astype("int64")
    name = sys.argv[2] if len(sys.argv) > 2 else "ohlc.parquet"
    df.to_parquet(os.path.join(H, name), index=False, compression="zstd")
    print(f"saved {df['ticker'].nunique()} tickers, {len(df)} rows, {os.path.getsize(os.path.join(H, name)) / 1e6:.1f} MB")

if __name__ == "__main__":
    main()
