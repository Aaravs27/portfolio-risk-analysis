import yfinance as yf
import pandas as pd

def load_price_data(tickers, start="2020-01-01", end="2025-01-01"):
    """
    Downloads closing price data for given stock tickers.
    Handles Yahoo Finance schema changes gracefully.
    """

    data = yf.download(tickers, start=start, end=end, group_by="ticker")

    prices = pd.DataFrame()

    # Case 1: Multiple tickers → multi-index columns
    if isinstance(data.columns, pd.MultiIndex):
        for ticker in tickers:
            if "Adj Close" in data[ticker]:
                prices[ticker] = data[ticker]["Adj Close"]
            else:
                prices[ticker] = data[ticker]["Close"]

    # Case 2: Single ticker → normal columns
    else:
        if "Adj Close" in data.columns:
            prices[tickers[0]] = data["Adj Close"]
        else:
            prices[tickers[0]] = data["Close"]

    return prices.dropna()
