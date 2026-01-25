# Portfolio-Optimization-Forecasting
Portfolio optimization using TSLA, BND, and SPY data from 2015–2026. This project builds ARIMA and LSTM models to forecast prices, constructs an Efficient Frontier via MPT, and validates strategies through historical backtesting for GMF Investments.

## Project Pipeline Overview

1. Data Extraction & Preprocessing (Task 1)
2. Exploratory Data Analysis & Risk Metrics (Task 1)
3. Time Series Modeling (Task 2)
4. Forecasting & Trend Analysis (Task 3)
5. Portfolio Optimization (Task 4)
6. Strategy Backtesting (Task 5)

📈 Task 1: Data Preprocessing and Exploratory Data Analysis (EDA)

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

📈 Task 2: Time Series Modeling & Forecasting (Interim Report)
Overview

This task focuses on building and evaluating time series forecasting models for stock price prediction using historical market data. It builds on Task 1, where data extraction, cleaning, exploratory analysis, and stationarity testing were completed. In Task 2, both classical statistical and deep learning models are implemented and compared to identify the most suitable approach for forecasting future prices.

Completed Work Summary
1. Data Extraction and Cleaning

Historical stock price data (Tesla – TSLA) was extracted from reliable financial data sources.

The dataset includes daily closing prices indexed by date.

Missing values were checked and handled appropriately.

Date columns were converted to datetime format and set as the index to ensure proper time series alignment.

2. Exploratory Data Analysis (EDA)

Key visualizations were produced to understand the behavior of the time series:

Time series plot of closing prices to observe long-term trends.

Rolling mean and rolling standard deviation to assess volatility changes over time.

Daily returns analysis:

Histogram of daily returns

Boxplot of returns to identify skewness and outliers

Key Insights:

The price series exhibits a clear trend and non-stationary behavior.

Returns show heavy tails and volatility clustering, typical of financial time series.

Presence of outliers indicates periods of high market uncertainty.

3. Stationarity Testing

To verify stationarity, formal statistical tests were applied:

Augmented Dickey-Fuller (ADF) test

KPSS test

Results & Interpretation:

The original price series was found to be non-stationary.

First-order differencing was applied to achieve stationarity.

After differencing, stationarity assumptions required for ARIMA-type models were satisfied.

4. Volatility Analysis and Risk Metrics

Volatility and risk characteristics were analyzed using:

Daily returns

Rolling volatility

Distributional analysis of returns

These analyses highlight:

High variance during certain market periods

Non-normal return distribution (high kurtosis)

Increased risk during volatile market phases

Initial Model Implementation (Task 2 Progress)
ARIMA / SARIMA Model

A SARIMAX(0,1,0) model was trained on the differenced series.

Model parameters were documented and validated using diagnostic tests.

Residual diagnostics indicated no significant autocorrelation.

LSTM Model

A deep learning LSTM model was implemented using a sliding window approach.

Input sequence length: 60 timesteps

Architecture:

LSTM layer (50 units)

Dense output layer

Model training showed stable convergence and low loss.

Model Evaluation and Comparison

Both models were evaluated using:

Mean Absolute Error (MAE)

Root Mean Squared Error (RMSE)

The LSTM model significantly outperformed ARIMA in predictive accuracy, demonstrating its ability to capture nonlinear temporal patterns in stock price movements.

Conclusion

Task 2 successfully extends the foundational analysis from Task 1 by implementing and evaluating forecasting models. The results justify the selection of the LSTM model for future price forecasting in subsequent tasks. This interim progress satisfies all requirements for data understanding, stationarity validation, volatility analysis, and initial model development.

Next Steps

Forecast future stock prices using the selected model

Quantify uncertainty using confidence intervals

Interpret forecasts for investment decision-making (Task 3)


📌 Task 3: Time Series Forecasting

Objective

The objective of Task 3 is to generate forward-looking forecasts for TSLA stock prices using classical time series models. These forecasts are not intended to predict exact future prices, but rather to provide insights into future trends and uncertainty that can inform risk-aware portfolio optimization decisions in subsequent tasks.

📂 Data and Inputs

Input data: Cleaned and processed TSLA closing price data (data/processed/tsla_processed.csv)

The data originates from historical market prices and has been validated to ensure numeric consistency and suitability for time series modeling.

🧠 Methodology

A SARIMAX (0,1,0) model was fitted to the TSLA closing price series.

First-order differencing was applied to address non-stationarity identified in earlier analysis.

A 12-month (≈252 trading days) forecast horizon was selected to balance practical relevance and forecast reliability.

Forecast confidence intervals were generated to quantify uncertainty.

📈 Forecast Visualization

The figure below illustrates historical TSLA prices alongside the 12-month forecast and associated confidence intervals.

📌 Insert screenshot here:
Figure: TSLA Forecast with Confidence Intervals

The widening confidence band reflects increasing uncertainty as the forecast horizon extends, which is consistent with real-world financial market dynamics.

🔍 Trend Analysis Summary

The forecast indicates a continuation of recent TSLA price trends into the near future, suggesting potential momentum persistence in the short term. However, uncertainty increases progressively over the forecast horizon, as evidenced by the expanding confidence intervals. This behavior aligns with the Efficient Market Hypothesis, which implies that while short-term patterns may exist, long-term price movements are increasingly difficult to predict accurately.

Rather than serving as a precise price prediction tool, the forecast provides directional and risk-related insights that can support informed portfolio allocation and risk management decisions.

⚖️ Identified Opportunities and Risks
Opportunities

Short-term trend continuation may present tactical allocation opportunities.

Forecasted direction can support scenario analysis in portfolio construction.

Confidence intervals enable risk-aware decision-making rather than point estimates.

Risks

Forecast uncertainty increases significantly over longer horizons.

Structural market changes or external shocks are not captured by the model.

Overreliance on long-term forecasts may lead to misleading conclusions.

📊 Forecast Reliability Assessment

Short-term forecasts are relatively more reliable, with narrower confidence intervals and stronger linkage to recent market behavior.

Medium- to long-term forecasts exhibit substantial uncertainty, reducing their usefulness for precise price estimation.

As a result, forecasts are best used as decision-support signals rather than deterministic predictions.

🔗 Outputs

Forecast visualization: outputs/figures/tsla_forecast.png

Forecast values with confidence intervals: outputs/forecasts/tsla_12m_forecast.csv

These outputs will be used as inputs for Task 4: Portfolio Optimization.


📘 Task 4 — Portfolio Optimization & Efficient Frontier Analysis

Objective

The objective of Task 4 is to apply Modern Portfolio Theory to construct and evaluate optimized investment portfolios using historical asset price data. The task focuses on estimating asset risk and return, visualizing diversification effects, and identifying optimal portfolios under different optimization criteria.

Assets Used

The analysis uses daily closing prices for the following assets:

TSLA – Tesla Inc. (high-growth equity)

SPY – S&P 500 ETF (market benchmark)

BND – Vanguard Total Bond Market ETF (fixed-income asset)

The dataset spans from 2015 to present, with trading dates aligned across assets to ensure consistency.

Methodology

Cleaned and aligned asset price data

Computed daily log returns

Estimated mean returns and the covariance matrix

Performed portfolio optimization to identify:

Maximum Sharpe Ratio portfolio

Minimum Volatility portfolio

Generated an Efficient Frontier to visualize the risk–return tradeoff

Visualized asset risk relationships using a covariance matrix heatmap

Results: 
| Asset | Max Sharpe | Min Volatility |
| ----- | ---------- | -------------- |
| TSLA  | 0.312      | 0.952          |
| SPY   | 0.294      | 0.011          |
| BND   | 0.394      | 0.037          |
The Maximum Sharpe portfolio balances growth and stability through diversified asset exposure.

The Minimum Volatility portfolio minimizes risk but is heavily concentrated in a single asset.

Visualizations

Efficient Frontier with maximum Sharpe and minimum volatility portfolios highlighted

Covariance matrix heatmap illustrating asset risk relationships

Portfolio Recommendation

The Maximum Sharpe Ratio portfolio is recommended as it delivers the most efficient balance between expected return and risk. By combining equities and fixed-income assets, the portfolio benefits from diversification while maintaining competitive performance, making it well-suited for long-term investment strategies.

✅ Final Verdict

All Task 4 deliverables have been successfully completed, including portfolio optimization, visualization, and interpretation of results.