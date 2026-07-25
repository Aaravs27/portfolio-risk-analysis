import numpy as np 
import pandas as pd

def compute_returns(price_df):
    # Compute daily log returns from price data 
    return np.log(price_df / price_df.shift(1)).dropna()

def portfolio_performance(weights, returns):
    """
    Calculates annualized portfolio return and volatility.

    Parameters:
        weights (np.array): Portfolio weights
        returns (pd.DataFrame): Daily asset returns

    Returns:
        tuple: (annual_return, annual_volatility)
    """

    mean_daily_returns = returns.mean()
    cov_matrix = returns.cov()

    annual_return = np.sum(mean_daily_returns * weights) * 252
    annual_volatility = np.sqrt(np.dot(weights.T, np.dot(cov_matrix * 252, weights)))

    return annual_return, annual_volatility

def sharpe_ratio(port_return, port_volatility, risk_free_rate = 0.03):
    return (port_return - risk_free_rate) / port_volatility


