# Pair Trading Experiment

# Imports
import yfinance as yf
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
# pyinstaller has been installed

# Get tickers
ticker1 = yf.Ticker("AAPL")
ticker2 = yf.Ticker("MSFT")
print(ticker1.info)
print(ticker2.info)

# Get ticker data for the past 3 months
data1 = ticker1.history(period="3mo")
data2 = ticker2.history(period="3mo")

# Enter at Delta = 0.02, Exit at Delta = 0.01
data1["Delta"] = data1["Close"].pct_change()
data2["Delta"] = data2["Close"].pct_change()
print(data1.head())
print(data2.head())

# Macro values
BUY_THRESHOLD = 0.02
SELL_THRESHOLD = -0.01
INITIAL_CAPITAL = 10000

for ticker_name, data in [("AAPL", data1), ("MSFT", data2)]:

    # initial setup
    data["Delta Signal"] = 0
    cash = INITIAL_CAPITAL
    shares = 0
    holding = False

    for idx, row in data.iterrows():

        delta = row["Delta"]
        price = row["Close"]

        # first day has no delta so we skip it
        if pd.isna(delta):
            continue

        # Buy
        if (not holding) and (delta >= BUY_THRESHOLD):
            # set signal to 1, representing buy
            data.loc[idx, "Delta Signal"] = 1

            shares = cash / price
            cash = 0
            holding = True

        # Sell
        elif holding and (delta <= SELL_THRESHOLD):
            # set signal to -1, representing sell
            data.loc[idx, "Delta Signal"] = -1

            cash = shares * price
            shares = 0
            holding = False

    # If still holding at the end, sell at the last close
    if holding:
        cash = shares * data["Close"].iloc[-1]

    # Visualize the data
    print(f"\n{ticker_name}")
    print(data[["Close", "Delta", "Delta Signal"]])

    # Summary 
    print(f"Initial investment: ${INITIAL_CAPITAL:.2f}")
    print(f"Ending capital:   ${cash:.2f}")
    print(f"Profit/Loss:      ${cash - INITIAL_CAPITAL:.2f}")
    print(f"Return:           {(cash / INITIAL_CAPITAL - 1) * 100:.2f}%")

