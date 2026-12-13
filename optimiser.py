import pandas as pd
import numpy as np
annual_return = pd.read_csv("data/annual_returns.csv", index_col=0).iloc[:, 0]
covariance = pd.read_csv("data/covariance.csv", index_col=0)
rng = np.random.default_rng(42)
weights = rng.random(len(annual_return))
weights = weights / weights.sum()
print(weights.round(3))
print(weights.sum())
test_weights = np.array([0.5, 0, 0, 0, 0.5])
test_return = test_weights @ annual_return
print(test_return)

portfolio_return = weights @ annual_return
print(portfolio_return)
test_volatility = np.sqrt(test_weights @ covariance @ test_weights)
print(test_volatility)

portfolio_volatility = np.sqrt(weights @ covariance @ weights)
print(portfolio_volatility)
risk_free_rate = 0.043

test_sharpe = (test_return - risk_free_rate) / test_volatility
print(test_sharpe)

portfolio_sharpe = (portfolio_return - risk_free_rate) / portfolio_volatility
print(portfolio_sharpe)