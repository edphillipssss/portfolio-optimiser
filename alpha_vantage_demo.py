import os
import requests
import pandas as pd
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("ALPHA_VANTAGE_KEY")
url = "https://www.alphavantage.co/query"
params = { "function": "TIME_SERIES_DAILY",
    "symbol": "AAPL",
    "apikey": api_key,}
try:
    response = requests.get(url, params=params, timeout=10)
except requests.exceptions.RequestException as error:
    print("Could not reach Alpha Vantage:", error)
    raise SystemExit("Stopping: no connection.")
data = response.json()
if "Time Series (Daily)" not in data:
    print("Request failed. Alpha Vantage said:", data)
    raise SystemExit("Stopping: no price data received.")
daily = data["Time Series (Daily)"]
df = pd.DataFrame.from_dict(daily, orient="index")
df = df.astype(float)
df.index = pd.to_datetime(df.index)
df = df.sort_index()
prices = df[["4. close"]]
prices = prices.rename(columns={"4. close": "Apple"})
print(prices.head())