import pandas as pd

def sma(series: pd.Series, window: int) -> pd.Series:
    return series.rolling(window=window, min_periods=window).mean()

def sma_crossover_signals(close: pd.Series, fast: int, slow: int) -> pd.Series:
    if fast >= slow:
        raise ValueError("fast SMA must be < slow SMA")
    fast_sma = sma(close, fast)
    slow_sma = sma(close, slow)
    long = (fast_sma > slow_sma).astype(int)
    return long.shift(1).fillna(0)
