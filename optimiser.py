import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from chart_style import apply_style

apply_style()
annual_return = pd.read_csv("data/annual_returns.csv", index_col=0).iloc[:, 0]
covariance = pd.read_csv("data/covariance.csv", index_col=0)
risk_free_rate = 0.043
rng = np.random.default_rng(42)
results = []

for _ in range(10000):
    weights = rng.random(len(annual_return))
    weights = weights / weights.sum()
    port_return = weights @ annual_return
    port_volatility = np.sqrt(weights @ covariance @ weights)
    sharpe = (port_return - risk_free_rate) / port_volatility
    results.append([port_return, port_volatility, sharpe] + list(weights))
columns = ["Return", "Volatility", "Sharpe"] + list(annual_return.index)
portfolios = pd.DataFrame(results, columns=columns)
max_sharpe = portfolios.loc[portfolios["Sharpe"].idxmax()]
min_volatility = portfolios.loc[portfolios["Volatility"].idxmin()]
max_return = portfolios.loc[portfolios["Return"].idxmax()]

print("Highest Sharpe ratio:")
print(max_sharpe.round(3))
print("Lowest volatility:")
print(min_volatility.round(3))
print("Highest return:")
print(max_return.round(3))
fig, ax = plt.subplots(figsize=(9, 6))
points = ax.scatter(
    portfolios["Volatility"],
    portfolios["Return"],
    c=portfolios["Sharpe"],
    cmap="viridis",
    s=5,
)
fig.colorbar(points, label="Sharpe ratio")
ax.scatter(max_sharpe["Volatility"], max_sharpe["Return"],
           color="red", marker="D", s=300, edgecolor="black", label="Highest Sharpe ratio")
ax.scatter(min_volatility["Volatility"], min_volatility["Return"],
           color="orange", marker="D", s=300, edgecolor="black", label="Lowest volatility")

stock_volatility = np.sqrt(np.diag(covariance))
ax.scatter(stock_volatility, annual_return, color="black", s=40, label="Individual stocks")
for name, x, y in zip(annual_return.index, stock_volatility, annual_return):

    ax.annotate(name, (x, y), textcoords="offset points", xytext=(6, 4))
ax.set_title("Efficient frontier: 10,000 random portfolios, Dec 2021 to Dec 2026")
ax.set_xlabel("Annual volatility (risk)")
ax.set_ylabel("Annual return")
ax.xaxis.set_major_formatter(PercentFormatter(1.0))
ax.yaxis.set_major_formatter(PercentFormatter(1.0))
ax.legend()
fig.savefig("outputs/efficient_frontier.png", dpi=150, bbox_inches="tight")
plt.show()