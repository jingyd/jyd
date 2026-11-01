# QuantLab：A-share Moving Average Crossover Backtesting Project

## 1. Project overview

QuantLab is a Python-based quantitative research project that downloads,
validates, processes and backtests historical A-share market data. The
current example uses China Construction Bank (建设银行, ticker `601939`)
and a dual moving-average crossover strategy.

The project is intended to demonstrate a reproducible research workflow:
data acquisition → data validation → indicator calculation → signal
generation → backtesting → performance analysis.

**Important:** The current backtest is an educational/research
implementation, not investment advice or a claim of a profitable trading
system. On the current sample, the dual moving-average strategy
underperformed the buy-and-hold benchmark.

## 2. Strategy and execution assumptions

The strategy uses two simple moving averages:

-   Short moving average: MA5, the rolling mean of the most recent 5
    closing prices.
-   Long moving average: MA20, the rolling mean of the most recent 20
    closing prices.
-   Golden cross: MA5 crosses from at or below MA20 to above MA20; this
    generates a buy signal.
-   Death cross: MA5 crosses from at or above MA20 to below MA20; this
    generates a sell signal.

To avoid using information that would not have been available at the
time of execution, the signal is shifted by one trading day. A signal
calculated from the previous trading day's data is executed at the next
trading day's open, as implemented in the backtest.

The implementation models a long-only strategy. It does not currently
include commissions, stamp duty, slippage, market impact, dividends or
other corporate-action cash flows. The final open position is valued
using the final available closing price. These assumptions can
materially affect reported results and should be stated when
interpreting the backtest.

## 3. Data

-   Instrument: China Construction Bank (建设银行), `601939`.
-   Data file: `data/ccb_601939.csv`.
-   Sample period: 2023-01-03 through 2026-10-28 (based on the current
    local dataset).
-   Observations: 923 rows (based on the current local dataset).
-   Fields: `date`, `open`, `high`, `low`, `close`, `volume`.
-   Data interface: AKShare; the project downloads the data and saves it
    locally before subsequent analysis.

The main backtest uses the unadjusted dataset `ccb_601939.csv`. An
optional forward-adjusted download script is included as a separate
utility; its output is not required for the current main backtest. The
adjusted-data download previously encountered a remote connection
failure, so no adjusted file is assumed to exist.

### Data source and attribution

Market data is retrieved through the AKShare Python package. AKShare is
an open-source data interface; the upstream project is available at:

https://github.com/akfamily/akshare

The market data itself is provided by the upstream data source accessed
through AKShare, not authored by this project. Users should review the
upstream provider's terms and verify data suitability before using it
for research or other purposes.

The moving-average crossover rule is a conventional technical-analysis
rule. The project code was implemented for this exercise with
AI-assisted development; it should not be represented as a verbatim
reproduction of a particular third-party source unless such a source is
separately documented.

## 4. Project structure

``` text
QuantLab/
├── data/
│   ├── ccb_601939.csv
│   ├── ccb_601939_signals.csv
│   ├── ccb_601939_backtest.csv
│   ├── ccb_601939_performance.csv
│   └── equity_curve.png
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
```

The list above describes the expected/current project layout. Some
generated data files are created by running the scripts and may not be
present in a fresh checkout until the workflow is run.

### Main modules

  -----------------------------------------------------------------------
  File                                Responsibility
  ----------------------------------- -----------------------------------
  `download_data.py`                  Downloads the main historical
                                      dataset and saves it under `data/`.

  `download_adjusted_data.py`         Optional utility for downloading
                                      forward-adjusted data into a
                                      separate file.

  `check_data.py`                     Checks required columns, missing
                                      values, duplicate dates, date order
                                      and basic numeric validity.

  `moving_average.py`                 Calculates MA5 and MA20 and saves
                                      the indicator dataset.

  `signals.py`                        Identifies golden-cross and
                                      death-cross signals, with next-day
                                      execution alignment.

  `backtest.py`                       Simulates the long-only strategy
                                      and writes daily backtest results.

  `performance.py`                    Calculates and compares risk/return
                                      statistics and creates the
                                      equity-curve chart.

  `trade_tools.py`                    Provides a reusable trade profit
                                      and return calculation helper.

  `tests/`                            Contains automated tests for data
                                      outputs and key backtest logic.

  `requirements.txt`                  Lists Python package dependencies.

  `quantlab_environment.yml`          Defines a portable Conda
                                      environment baseline.
  -----------------------------------------------------------------------

## 5. Environment setup

The project was developed and tested on Windows with Python 3.11 in a
Conda environment. Both Miniconda and Anaconda can be used.

Create and activate the environment:

``` bash
conda env create -f quantlab_environment.yml
conda activate quantlab
```

Install project dependencies:

``` bash
python -m pip install -r requirements.txt
```

If the environment already exists, activate it and install/update
dependencies with the same `pip install` command.

## 6. Run the workflow

Run commands from the project root directory:

``` bash
python download_data.py
python check_data.py
python moving_average.py
python signals.py
python backtest.py
python performance.py
```

Run automated tests:

``` bash
pytest -v
```

The download step requires network access. Once the data has been saved
locally, the downstream analysis scripts read the local CSV file.

## 7. Current validation and results

The current local dataset passed the data checks:

-   923 rows.
-   Date range: 2023-01-03 to 2026-10-28.
-   No missing values in the checked fields.
-   No duplicate dates.
-   Dates in ascending order.
-   No non-positive prices or negative trading volume detected.

The automated test suite completed successfully with **9 passed**.

### Backtest results currently observed

  Metric                    Dual MA strategy   Buy and hold
  ----------------------- ------------------ --------------
  Annualized return                    7.20%         22.33%
  Annualized volatility               16.22%         19.89%
  Sharpe ratio                          0.51           1.11
  Maximum drawdown                   -21.11%        -16.36%
  Cumulative return                   28.95%        109.06%

These values are the results from the current local run and depend on
the dataset, assumptions and implementation. The strategy underperformed
buy and hold in both cumulative return and the reported Sharpe ratio,
and its maximum drawdown was larger in magnitude. The results therefore
do not support a claim that this strategy outperformed the benchmark.

Generated outputs include:

-   `data/ccb_601939_signals.csv`
-   `data/ccb_601939_backtest.csv`
-   `data/ccb_601939_performance.csv`
-   `data/equity_curve.png`

## 8. Limitations and possible improvements

1.  Add realistic transaction costs, stamp duty and slippage.
2.  Compare unadjusted and adjusted-price workflows and document
    corporate-action treatment.
3.  Add parameter sensitivity tests for moving-average windows.
4.  Use out-of-sample or walk-forward evaluation to reduce overfitting
    risk.
5.  Add benchmark and risk-free-rate assumptions explicitly to the
    Sharpe calculation.
6.  Expand tests to cover edge cases, invalid data and transaction
    accounting.
7.  Consider multiple securities and portfolio-level position sizing.

## 9. Development and AI assistance disclosure

AI tools were used to assist with code drafting, debugging,
documentation and workflow guidance. The project owner should be
prepared to explain the code, assumptions, test cases and observed
results independently during review or interview.

## 10. Submission materials checklist

Complete these items before final submission:

-   [ ] Confirm the exact recruitment channel / platform name: **to be
    filled in**.
-   [ ] Confirm the final GitHub repository URL and visibility.
-   [ ] Include the final source code and locally reproducible
    data/output files.
-   [ ] Record a real IDE debugging walkthrough covering environment
    setup, key strategy logic and result generation.
-   [ ] Upload the recording to the requested platform and add its share
    link: **to be filled in**.
-   [ ] Add the final resume and any required application details.
-   [ ] Confirm that the recipient can access the repository, data and
    recording.

------------------------------------------------------------------------

Document status: prepared from the current project context and reported
successful local test run. Recheck generated files and figures before
final submission.
