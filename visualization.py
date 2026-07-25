import matplotlib.pyplot as plt

def plot_correlation(returns):
    # Plot correlation matrix heatmap 

    corr = returns.corr()
    plt.imshow(corr, cmap = "coolwarm")
    plt.colorbar()
    plt.xticks(range(len(corr)), corr.columns, rotation = 45)
    plt.yticks(range(len(corr)), corr.columns)
    plt.title("Asset Correlation Matrix")
    plt.tight_layout()
    plt.show()

def plot_efficient_frontier(results):
    """
    results: List of [return, volatility, sharpe]
    """
    
    results = list(zip(*results))
    returns, vols, sharpes = results 

    plt.scatter(vols, returns, c = sharpes, cmap = "viridis")
    plt.colorbar(label = "Sharpe Ratio")
    plt.xlabel("Volatility")
    plt.ylabel("Return")
    plt.title("Efficient Frontier")
    plt.show()

