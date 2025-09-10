import pandas as pd
from src.strategy import sma_crossover_signals

def test_signals():
    s = pd.Series([1,2,3,4,5,6,7,8,9,10], dtype=float)
    sig = sma_crossover_signals(s, fast=2, slow=3)
    assert set(sig.unique()).issubset({0,1})
    assert len(sig) == len(s)
