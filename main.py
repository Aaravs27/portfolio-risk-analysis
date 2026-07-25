import numpy as np 
from data_loader import load_price_data
from analysis import compute_returns, portfolio_performance, sharpe_ratio
from visualization import plot_correlation, plot_efficient_frontier


# My input
tickers = ["AAPL", "MSFT", "GOOGL"]
weights = np.array([0.4, 0.3, 0.3])

# load data
prices = load_price_data(tickers)

# compute returns
returns = compute_returns(prices)

# Portfolio performance
port_return, port_vol = portfolio_performance(weights, returns)
sr = sharpe_ratio(port_return, port_vol)

print("Annual Return:", round(port_return,3))
print("Volatility:", round(port_vol, 3))
print("Sharpe Ratio:", round(sr, 3))

# Plot correlation matrix 
plot_correlation(returns)

# Generating efficient Frontier
results = []
num_portfolios = 500

for _ in range(num_portfolios):
    weights = np.random.random(len(tickers))
    weights /= np.sum(weights)
    
    ret, vol = portfolio_performance(weights, returns)
    sr = sharpe_ratio(ret, vol)
    
    results.append([ret, vol, sr])

plot_efficient_frontier(results)