QuantLab：A-Share Moving Average Crossover Backtesting Project

1. Project Overview

QuantLab is a Python-based quantitative research project for downloading, validating, processing and backtesting historical A-share market data.

The current research example uses China Construction Bank (建设银行, ticker 601939.SH) and a dual moving-average crossover strategy.

The project demonstrates a reproducible quantitative research workflow:

Data acquisition → Data validation → Indicator calculation → Signal generation → Backtesting → Performance analysis.

This project is intended for programming practice and quantitative research demonstration. It is not investment advice or a claim of a profitable trading system.

On the current sample, the dual moving-average strategy underperformed the buy-and-hold benchmark.

2. Strategy and Execution Assumptions

The strategy uses two simple moving averages:

* Short moving average: MA5, calculated from the latest 5 closing prices.
* Long moving average: MA20, calculated from the latest 20 closing prices.
* Golden cross: MA5 crosses above MA20, generating a buy signal.
* Death cross: MA5 crosses below MA20, generating a sell signal.

Signals are generated using closing-price information and shifted by one trading day. Orders are executed at the next trading day’s opening price.

The backtest uses a long-only trading model.

The final open position is valued using the closing price of the final available trading day.

The current implementation does not include:

* Brokerage commissions.
* Stamp duty.
* Slippage and market impact.
* Dividend reinvestment or other corporate-action cash flows.

These assumptions may materially affect the reported results.

3. Data

* Instrument: China Construction Bank (建设银行), 601939.
* Main data file: data/ccb_601939.csv.
* Data period: 2023-01-03 to 2026-10-28.
* Number of observations: 923.
* Fields: date, open, high, low, close, volume.
* Data interface: AKShare.

The historical market data is downloaded through AKShare and saved locally as a CSV file. Subsequent analysis scripts read the local dataset.

The main backtest uses unadjusted historical prices. An optional forward-adjusted data download script is also included, but adjusted data is not required by the current main workflow. The previous adjusted-data download attempt encountered a remote connection failure, so no adjusted dataset is assumed to exist.

Data Source and Attribution

Market data is accessed through the AKShare Python package.

Upstream project:

https://github.com/akfamily/akshare

The market data is supplied by the upstream data provider accessed through AKShare and is not authored by this project.

The moving-average crossover rule is a conventional technical-analysis method. The implementation was developed for this exercise with AI-assisted development and is not claimed to be a verbatim reproduction of a specific third-party source.

4. Project Structure

QuantLab/
├── data/
│   ├── ccb_601939.csv
│   ├── ccb_601939_ma.csv
│   ├── ccb_601939_signals.csv
│   ├── ccb_601939_backtest.csv
│   ├── ccb_601939_returns.csv
│   ├── ccb_601939_performance.csv
│   └── equity_curve.png
├── docs/
│   └── PROJECT_DOCUMENTATION.md
├── source/
│   └── SOURCE_NOTES.md
├── tests/
│   ├── test_backtest.py
│   └── test_backtest_logic.py
├── examples/
│   └── calculate_returns.py
├── backtest.py
├── check_data.py
├── download_data.py
├── download_adjusted_data.py
├── moving_average.py
├── signals.py
├── performance.py
├── trade_tools.py
├── requirements.txt
├── quantlab_environment.yml
├── pytest.ini
├── README.md
└── PROJECT_SUMMARY.md

Generated CSV files and the equity-curve image are produced by running the corresponding scripts.

Main Modules

File	Responsibility
download_data.py	Downloads historical market data and saves it under data/.
download_adjusted_data.py	Optional utility for downloading forward-adjusted data.
check_data.py	Checks required columns, missing values, duplicate dates, date order and numeric validity.
moving_average.py	Calculates MA5 and MA20.
signals.py	Generates golden-cross and death-cross signals with next-day execution alignment.
backtest.py	Simulates the long-only strategy and generates daily backtest results.
performance.py	Calculates risk and return statistics and generates the equity-curve chart.
trade_tools.py	Provides a reusable trade profit and return calculation helper.
tests/	Contains automated tests for backtest outputs and core strategy logic.
examples/	Contains an example return-calculation script.

5. Environment Setup

The project was developed and tested on Windows using Python 3.11 in a Conda environment.

Both Miniconda and Anaconda can be used.

Create the environment:

conda env create -f quantlab_environment.yml

Activate the environment:

conda activate quantlab

Install dependencies:

python -m pip install -r requirements.txt

If the environment already exists, activate it and install the dependencies using the same pip command.

6. Run the Workflow

Run the following commands from the project root directory.

Step 1: Download Historical Data

python download_data.py

This step requires an internet connection.

Step 2: Validate Data

python check_data.py

Step 3: Calculate Moving Averages

python moving_average.py

Step 4: Generate Trading Signals

python signals.py

Step 5: Run Backtest

python backtest.py

Step 6: Calculate Performance

python performance.py

Step 7: Run Automated Tests

pytest -v

After historical data has been downloaded and saved locally, the downstream analysis scripts use the local CSV file rather than requiring repeated online data requests.

7. Data Validation and Backtest Results

Data Validation

The current local dataset passed the following checks:

* 923 observations.
* Date range: 2023-01-03 to 2026-10-28.
* No missing values in the checked fields.
* No duplicate dates.
* Dates are in ascending order.
* No non-positive prices detected.
* No negative trading volume detected.

Automated Tests

The automated test suite completed successfully:

9 passed

Backtest Results

The following results were obtained from the current local backtest:

Metric	Dual MA Strategy	Buy and Hold
Cumulative Return	28.95%	109.06%
Annualized Return	7.20%	22.33%
Annualized Volatility	16.22%	19.89%
Sharpe Ratio	0.51	1.11
Maximum Drawdown	-21.11%	-16.36%

Result Interpretation

During the current sample period, the dual moving-average strategy underperformed the buy-and-hold benchmark in cumulative return and annualized return.

Its Sharpe ratio was also lower, while its maximum drawdown was larger in magnitude.

Therefore, the current results do not demonstrate that the dual moving-average strategy outperformed the benchmark.

This comparison highlights the importance of evaluating both returns and risks when studying quantitative trading strategies.

Generated Outputs

The main generated files include:

* data/ccb_601939_ma.csv
* data/ccb_601939_signals.csv
* data/ccb_601939_backtest.csv
* data/ccb_601939_returns.csv
* data/ccb_601939_performance.csv
* data/equity_curve.png

8. Limitations and Future Improvements

The current implementation has several limitations:

1. Transaction costs, stamp duty and slippage are not included.
2. Dividend reinvestment and corporate actions are not modeled.
3. The research currently focuses on one stock.
4. Parameter sensitivity analysis has not yet been completed.
5. Out-of-sample and walk-forward testing have not yet been implemented.
6. Further testing of edge cases and transaction accounting is needed.

Possible future improvements include:

* Adding realistic transaction costs.
* Comparing adjusted and unadjusted price data.
* Testing different moving-average parameter combinations.
* Conducting out-of-sample and walk-forward evaluation.
* Extending the research to multiple securities.
* Improving portfolio-level position sizing and risk management.

9. Development and AI Assistance Disclosure

AI tools were used to assist with code drafting, debugging, documentation and workflow guidance.

The project owner should be able to explain the core implementation, trading assumptions, test cases and observed results independently during technical review or an interview.

10. Submission Materials Checklist

* [x]	Project source code organized.
* [x]	Historical data and generated result files prepared.
* [x]	Project documentation prepared.
* [x]	Source notes prepared.
* [x]	Automated tests completed successfully.
* [x]	GitHub repository synchronized.
* [ ]	Record an IDE debugging walkthrough covering environment setup, key strategy logic and result generation.
* [ ]	Upload the recording and add its share link.
* [ ]	Include the final resume and required application materials.
* [ ]	Verify that the recipient can access the repository, data and recording.

⸻

Document Status: Prepared based on the current local project structure, dataset and reported successful test run. Re-run the workflow and verify generated outputs before final submission.