import pandas as pd
import yfinance as yf

def get_ohlcv(symbol: str, start: str, end: str, interval: str = "1d") -> pd.DataFrame:
    df = yf.download(symbol, start=start, end=end, interval=interval, progress=False)
    if df.empty:
        raise ValueError(f"No data for {symbol} {start} to {end}")
    return df.dropna(subset=["Close"])
