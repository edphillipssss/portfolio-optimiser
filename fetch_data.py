import yfinance as yf
import pandas as pd
tickers = ["AAPL", "MSFT", "NVDA", "AMZN", "GOOGL"]
data = yf.download(tickers, period="5y")
prices = data["Close"]
names = {
    "AAPL": "Apple",
    "MSFT": "Microsoft",
    "NVDA": "Nvidia",
    "AMZN": "Amazon",
    "GOOGL": "Alphabet",
}
prices = prices.rename(columns=names)
prices = prices.dropna()
prices.columns.name = None
if len(prices) < 1000:
    print("Only", len(prices), "complete rows downloaded.")
    raise SystemExit("Stopping: download incomplete, file not saved.")
prices.to_csv("data/prices.csv")
check = pd.read_csv("data/prices.csv", index_col=0, parse_dates=True)
print(check.head())
print(check.shape)
