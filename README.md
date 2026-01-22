# Portfolio-Optimization-Forecasting
Portfolio optimization using TSLA, BND, and SPY data from 2015–2026. This project builds ARIMA and LSTM models to forecast prices, constructs an Efficient Frontier via MPT, and validates strategies through historical backtesting for GMF Investments.


Task 1: Data Preprocessing and Exploratory Data Analysis (EDA)

Objective

The objective of Task 1 is to extract, clean, and explore historical financial data to establish a strong foundation for time series modeling and portfolio optimization. This step ensures data quality, reveals key market patterns, and validates statistical assumptions required for forecasting models.

Data Description

Historical daily price data was collected using the YFinance API for the following assets over the period January 1, 2015 to January 15, 2026:

TSLA – High-growth, high-volatility equity

BND – U.S. investment-grade bond ETF (low risk)

SPY – S&P 500 ETF (moderate risk, diversified exposure)

Each dataset includes Open, High, Low, Close, Adjusted Close prices, and trading volume.

Data Cleaning and Quality Assessment

The datasets were inspected for missing values, incorrect data types, and index inconsistencies. No missing values were detected, and all columns were correctly formatted. As a result, no interpolation or row removal was required. The data was deemed clean and suitable for time series analysis.

Exploratory Data Analysis

Key exploratory analyses were performed to understand price behavior and risk characteristics:

Visualization of closing prices to identify long-term trends

Computation and visualization of daily returns to assess volatility

Rolling 30-day volatility analysis to identify periods of market stress

Distribution analysis using histograms and boxplots to compare return variability across assets

These analyses highlighted Tesla’s high volatility, BND’s stability, and SPY’s balanced market behavior.

Stationarity Analysis

The Augmented Dickey-Fuller (ADF) test was applied to both price levels and daily returns. Price series for all assets were found to be non-stationary, while daily returns were stationary. This result aligns with financial theory and supports the use of differencing in ARIMA-based models.

Risk Metrics

Foundational risk metrics were computed, including:

Sharpe Ratio to evaluate risk-adjusted returns

Value at Risk (VaR) to assess downside risk

Tesla exhibited the highest risk and return, BND demonstrated strong capital preservation, and SPY provided a balanced risk-return profile.

Outcome

Task 1 successfully produced a clean, well-understood dataset with validated statistical properties and meaningful financial insights, providing a solid foundation for forecasting and portfolio optimization in subsequent tasks.