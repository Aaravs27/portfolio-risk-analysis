import numpy as np
import pandas as pd
from analysis import compute_returns, sharpe_ratio

def test_compute_returns():
    prices = pd.DataFrame({
        "A": [100, 110, 121],
        "B": [200, 180, 198]
    })
    
    returns = compute_returns(prices)
    
    assert returns.shape == (2, 2)
    assert not returns.isnull().values.any()

def test_sharpe_ratio():
    sr = sharpe_ratio(0.10, 0.20, 0.02)
    assert round(sr, 2) == 0.40
