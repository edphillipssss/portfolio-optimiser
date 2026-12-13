import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
prices = pd.read_csv("data/prices.csv", index_col=0, parse_dates=True)
returns = prices.pct_change().dropna()
annual_return = returns.mean() * 252
annual_volatility = returns.std() * np.sqrt(252)
growth = (1 + returns).cumprod()
running_peak = growth.cummax()
drawdown = growth / running_peak - 1
max_drawdown = drawdown.min()
summary = pd.DataFrame({
    "Annual return": annual_return,
    "Annual volatility": annual_volatility,
    "Growth of 1": growth.iloc[-1],
    "Max drawdown": max_drawdown,
})
print(summary.round(3))
summary.to_csv("outputs/summary.csv")
correlation = returns.corr()
print(correlation.round(2))
covariance = returns.cov() * 252
annual_return.to_csv("data/annual_returns.csv")
covariance.to_csv("data/covariance.csv")
print(covariance.round(3))
fig, ax = plt.subplots(figsize=(7, 6))
image = ax.imshow(correlation, cmap="Blues", vmin=0, vmax=1)
ax.set_xticks(range(len(correlation.columns)), correlation.columns)
ax.set_yticks(range(len(correlation.index)), correlation.index)
fig.colorbar(image)
ax.set_title("Correlation of daily returns, Dec 2021 to Dec 2026")
for i in range(len(correlation.index)):
    for j in range(len(correlation.columns)):
        value = correlation.iloc[i, j]
        colour = "white" if value > 0.7 else "black"
        ax.text(j, i, f"{value:.2f}", ha="center", va="center", color=colour)

fig.savefig("outputs/correlation_heatmap.png", dpi=150, bbox_inches="tight")
plt.show()

