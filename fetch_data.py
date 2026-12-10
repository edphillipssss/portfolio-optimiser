import os
import requests
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("ALPHA_VANTAGE_KEY")
print("Key loaded:", api_key is not None)
url = "https://www.alphavantage.co/query"
params = { "function": "TIME_SERIES_DAILY",
    "symbol": "AAPL",
    "apikey": api_key,}
response = requests.get(url, params=params)
print("Status code:", response.status_code)
data = response.json()
print(data.keys())
daily = data["Time Series (Daily)"]
print(len(daily))
dates = list(daily.keys())
print(dates[:5])
latest = dates[0]
print(daily[latest])
close = float(daily[latest]["4. close"])
print(close * 2)