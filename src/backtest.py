import pandas as pd
import numpy as np
from dataclasses import dataclass

@dataclass
class BacktestResult:
    equity: pd.Series
    returns: pd.Series
    trades: pd.DataFrame
    metrics: dict

def vector_backtest(price: pd.Series, signal: pd.Series, fee_bps: float = 0.0, cash: float = 10000.0):
    ret = price.pct_change().fillna(0.0)
    pos = signal.fillna(0).clip(0, 1)
    pos_shift = pos.shift(1).fillna(0)

    gross = pos_shift * ret
    fee = (pos - pos_shift).abs() * (fee_bps / 10000.0)
    net_ret = gross - fee

    equity = (1 + net_ret).cumprod() * cash

    metrics = {
        "Total Return": equity.iloc[-1] / equity.iloc[0] - 1,
        "Sharpe (rf=0)": (net_ret.mean() / net_ret.std()) * np.sqrt(252) if net_ret.std() > 0 else 0,
    }
    return BacktestResult(equity=equity, returns=net_ret, trades=pd.DataFrame(), metrics=metrics)
