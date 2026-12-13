import pandas as pd
import numpy as np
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

