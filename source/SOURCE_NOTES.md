# Source Notes — QuantLab

## 1. Market data

- Instrument: China Construction Bank (601939)
- Data file: data/ccb_601939.csv
- Data access package: AKShare
- AKShare project: https://github.com/akfamily/akshare
- The historical market data is retrieved through AKShare and saved locally before analysis.
- The project does not claim ownership of the underlying market data. Users should verify the upstream data provider's terms and data accuracy.

## 2. Strategy reference

The project implements a conventional dual moving-average crossover rule:
- MA5: 5-trading-day simple moving average.
- MA20: 20-trading-day simple moving average.
- Golden cross: buy signal.
- Death cross: sell signal.
- Signals are shifted to the next trading day for execution.

This is a standard technical-analysis method. No specific third-party strategy source is claimed as the original source of this implementation.

## 3. Code development disclosure

The project code was developed for this internship exercise with AI-assisted drafting, debugging and documentation. The project owner is responsible for reviewing and understanding the implementation and should be able to explain the strategy, assumptions, tests and results.

## 4. Backtest limitations

The current implementation does not include transaction fees, stamp duty, slippage, market impact or dividend cash flows. The current backtest results underperform the buy-and-hold benchmark; they are reported without modification or performance claims.

## 5. Reproducibility

See docs/PROJECT_DOCUMENTATION.md and requirements.txt for setup and execution instructions.
