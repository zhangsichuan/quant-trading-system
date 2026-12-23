# Quant Trading System: Moving Average Backtester

A Python backtester that tests a simple moving average crossover strategy
against buy and hold, using real historical stock prices.

## Question
Can a 20/50-day moving average crossover beat simply holding Apple stock?

## Method
- Data: AAPL daily prices from Yahoo Finance (yfinance), 2024-01-01 to 2026-12-01
- Rule: hold the stock when the 20-day average is above the 50-day average, otherwise hold cash
- Trades happen the day after the signal, so the test never uses future information
- Trading fee: 0.1% per trade
- Both strategies start with 10,000 pretend money; the first 50 days are skipped so both start fairly

## Results
![Strategy vs buy and hold](results.png)

| | Final value | Return | Worst drop | Sharpe |
|---|---|---|---|---|
| Moving average strategy | 14,490 | 44.9% | -25.0% | 0.79 |
| Buy and hold | 20,927 | 109.3% | -33.4% | 1.11 |

The strategy made 19 trades. It had a smaller worst drop but a lower return
and a lower Sharpe ratio, so on this data buy and hold was better.

## Limitations
- One stock and one period; Apple rose strongly, which is hard for any timing rule to beat
- Results changed when I moved the date window, so they are sensitive to the period
- Sharpe ratio uses daily returns and assumes a zero risk-free rate
- Past results do not predict future returns. This is a learning project, not investment advice

## Run it
pip install -r requirements.txt
python backtest.py