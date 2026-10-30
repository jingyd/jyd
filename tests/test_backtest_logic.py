
import pandas as pd

from backtest import simulate_backtest


def test_buy_signal_executes_next_day():
    """前一天收盘产生买入信号，下一天才执行买入。"""
    data = pd.DataFrame({
        "open": [10.0, 10.5, 11.0],
        "close": [10.0, 11.0, 12.0],
        "signal": [1, 0, 0],
    })

    result = simulate_backtest(data)

    assert result.loc[0, "trade"] == ""
    assert result.loc[1, "trade"] == "BUY"
    assert abs(
        result.loc[1, "strategy_return"] - (11 / 10.5 - 1)
    ) < 1e-9


def test_sell_signal_executes_next_day():
    """前一天收盘产生卖出信号，下一天开盘卖出。"""
    data = pd.DataFrame({
        "open": [10.0, 10.0, 12.0, 11.0],
        "close": [10.0, 11.0, 12.0, 10.0],
        "signal": [1, 0, -1, 0],
    })

    result = simulate_backtest(data)

    assert result.loc[1, "trade"] == "BUY"
    assert result.loc[3, "trade"] == "SELL"
    assert abs(
        result.loc[3, "strategy_return"] - (11 / 12 - 1)
    ) < 1e-9


def test_equity_matches_daily_returns():
    """每日净值应等于前一天净值乘以当天收益因子。"""
    data = pd.DataFrame({
        "open": [10.0, 10.0, 10.0, 10.0],
        "close": [10.0, 11.0, 12.0, 11.0],
        "signal": [1, 0, 0, -1],
    })

    result = simulate_backtest(data)

    for i in range(1, len(result)):
        expected = (
            result.loc[i - 1, "strategy_equity"]
            * (1 + result.loc[i, "strategy_return"])
        )

        assert abs(
            result.loc[i, "strategy_equity"] - expected
        ) < 1e-9

def test_no_buy_signal_keeps_strategy_in_cash():
    """没有买入信号时，策略应始终空仓，净值保持为 1。"""
    data = pd.DataFrame({
        "open": [10.0, 11.0, 12.0],
        "close": [10.5, 11.5, 12.5],
        "signal": [0, 0, 0],
    })

    result = simulate_backtest(data)

    assert (result["trade"] == "").all()
    assert (result["position"] == 0).all()
    assert (result["strategy_return"] == 0).all()
    assert (result["strategy_equity"] == 1.0).all()

def test_holding_without_sell_signal():
    """买入后没有卖出信号时，应持续持仓并计算每日收益。"""
    data = pd.DataFrame({
        "open": [10.0, 10.0, 11.0, 12.0],
        "close": [10.0, 11.0, 12.0, 13.0],
        "signal": [1, 0, 0, 0],
    })

    result = simulate_backtest(data)

    # 第二天开盘买入，此后持续持仓
    assert result.loc[1, "trade"] == "BUY"
    assert result.loc[1, "position"] == 1
    assert result.loc[2, "position"] == 1
    assert result.loc[3, "position"] == 1

    # 第二天收益：11 / 10 - 1 = 10%
    assert abs(result.loc[1, "strategy_return"] - 0.10) < 1e-9

    # 第三天收益：12 / 11 - 1
    assert abs(result.loc[2, "strategy_return"] - (12 / 11 - 1)) < 1e-9

    # 第四天收益：13 / 12 - 1
    assert abs(result.loc[3, "strategy_return"] - (13 / 12 - 1)) < 1e-9

    # 最终仍然持仓
    assert result.loc[3, "trade"] == ""
