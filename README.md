# Portfolio Optimiser: Modern Portfolio Theory in Python

(AI use disclamer at the bottom)

A Python project that analyses five years of daily prices for five large technology stocks and uses Modern Portfolio Theory (Markowitz, 1952) to find the portfolios with the best trade-off between risk and return.

![Efficient frontier](outputs/efficient_frontier.png)

## What it does

1. **Downloads data.** Five years of daily adjusted closing prices (December 2021 to December 2026) for Apple, Microsoft, Nvidia, Amazon and Alphabet.
2. **Measures each stock.** Annualised return, annualised volatility, growth of 1 unit invested, and maximum drawdown.
3. **Measures how the stocks move together.** Correlation and covariance matrices, with a correlation heatmap.
4. **Simulates 10,000 random portfolios.** For each one it calculates expected return, volatility and Sharpe ratio.
5. **Finds the best portfolios.** The highest Sharpe ratio, the lowest volatility and the highest return, and plots the efficient frontier.

## Key results

### Individual stocks (Dec 2021 to Dec 2026)

| Company   | Annual return | Annual volatility | Growth of 1 | Max drawdown |
|-----------|--------------:|------------------:|------------:|-------------:|
| Nvidia    | 44.8%         | 54.0%             | 4.56        | -63.7%       |
| Alphabet  | 18.0%         | 33.0%             | 1.86        | -43.6%       |
| Apple     | 17.6%         | 28.0%             | 1.97        | -33.4%       |
| Amazon    | 14.8%         | 36.9%             | 1.49        | -52.8%       |
| Microsoft | 10.1%         | 28.7%             | 1.35        | -37.0%       |

### Optimal portfolios (from 10,000 simulations)

| Portfolio             | Return | Volatility | Sharpe | Main holdings                                   |
|-----------------------|-------:|-----------:|-------:|-------------------------------------------------|
| Highest Sharpe ratio  | 32.1%  | 36.8%      | 0.755  | Nvidia 54%, Apple 35%                           |
| Lowest volatility     | 15.3%  | 24.3%      | 0.450  | Apple 47%, Microsoft 33%, Alphabet 19%          |

### Findings

- **High return came with high risk.** Nvidia returned the most but had the highest volatility and fell 63.7% from its peak in 2022.
- **More risk did not guarantee more return.** Amazon was riskier than Apple and earned less.
- **Diversification worked, but only partly.** Correlations between the stocks ranged from 0.45 to 0.62. The lowest-volatility portfolio (24.3%) was calmer than any single stock, and four of the five stocks sit below the efficient frontier. But in the 2022 sell-off four of the five stocks hit their worst point within weeks of each other.
- **The best risk-adjusted mix paired the two least correlated stocks.** The highest Sharpe portfolio is mostly Nvidia and Apple, which had the lowest correlation of any pair (0.45).
- **Volatility drag.** Nvidia's average annual return was 44.8%, but compounded growth was about 35.5% a year, because large swings reduce compound growth.

![Correlation heatmap](outputs/correlation_heatmap.png)

Discussion

Best performers. Nvidia returned 44.8% a year, turning 1 unit into 4.56. Its compound growth was closer to 35.5% a year, because large swings reduce compound growth (volatility drag).

Riskiest stocks. Nvidia was also the riskiest, with 54% volatility and a 63.7% fall from its peak in 2022. Higher risk did not guarantee higher return: Amazon was riskier than Apple but earned less.

Diversification. Correlations ranged from 0.45 to 0.62, so the stocks moved together, but not perfectly. The lowest-volatility portfolio (24.3%) was calmer than any single stock, and four of the five stocks sit below the efficient frontier. But in 2022 four of the five fell together, showing the limit of diversifying within one sector.

Best risk-adjusted portfolio. 54% Nvidia and 35% Apple, the least correlated pair, gave a Sharpe ratio of 0.755. That is about the same as Nvidia alone (0.75), but with a third less volatility (36.8% against 54%).

Next steps. Test whether the optimal weights hold up on data the optimiser has not seen, replace the random search with a formal optimiser, and add assets from other sectors.

## Limitations

- **Past returns do not predict future returns.** The results describe 2021 to 2026, a period dominated by the AI boom. A different five years would give different optimal weights.
- **Expected returns are the least reliable input.** Volatility and correlation tend to be more stable over time than returns.
- **Correlations change.** They rose during market falls, which is when diversification is needed most.
- **Only five technology stocks.** A portfolio across different industries or asset classes would diversify far more.
- **Random search is approximate.** 10,000 random portfolios outline the frontier but do not find the exact optimum. A hand-picked 50/50 Apple and Nvidia portfolio scored a Sharpe ratio of 0.756, slightly above the best random portfolio, and the true maximum-return portfolio (100% Nvidia) is never sampled.
- **Simplifying assumptions.** A fixed risk-free rate of 4.3% (US 3-month Treasury bill, December 2026) is used for the whole period, although rates were near zero in 2021. Transaction costs and taxes are ignored.

## Project structure

```
portfolio-optimiser/
├── fetch_data.py           # Downloads prices with yfinance, checks and saves them
├── analysis.py             # Returns, volatility, drawdown, correlation, covariance
├── optimiser.py            # 10,000 random portfolios and the efficient frontier
├── chart_style.py          # Shared chart style
├── alpha_vantage_demo.py   # Example of calling a REST API directly (Alpha Vantage)
├── data/                   # prices.csv, annual_returns.csv, covariance.csv
├── outputs/                # summary.csv and charts
└── requirements.txt        # Library versions
```

## How to run it

```bash
git clone https://github.com/edphillipssss/portfolio-optimiser.git
cd portfolio-optimiser
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python analysis.py     # performance summary, heatmap, covariance
python optimiser.py    # 10,000 portfolios and the efficient frontier
```

The price data is included in `data/prices.csv`, so the analysis can be reproduced exactly. To download fresh data, run `python fetch_data.py` first.

`alpha_vantage_demo.py` needs a free Alpha Vantage API key stored in a `.env` file as `ALPHA_VANTAGE_KEY=yourkey`. The main analysis does not need it.

## Data sources

- Yahoo Finance, via the `yfinance` library: daily adjusted closing prices.
- Alpha Vantage: used to learn API requests, JSON parsing and error handling. Its free tier does not provide five years of adjusted prices, so Yahoo Finance supplies the project data.
- US Treasury: 3-month Treasury bill yield for the risk-free rate.

## Tools

Python, Pandas, NumPy, Matplotlib, Requests, yfinance, Git.

Use of AI

I built this project in PyCharm as a learning exercise. All code is written by me other than aesthetic changes to graphs. I also used AI (claude, Anthrophic) to help troubleshoot occasional error messages.

an IndentationError from a missing try: line in my API error handling
Yahoo Finance blocking three of my five downloads, which silently saved an empty data file, and which I fixed by adding a check that stops the program before saving incomplete data
a ModuleNotFoundError caused by a file name that didn't match my import
chart markers not appearing because the marker symbol had been lost when copying code

The README was drafted by AI from my completed code and results, then reviewed and edited by me.
