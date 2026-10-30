
from pathlib import Path

import pandas as pd


def test_backtest_output_exists():
    """检查回测结果文件是否存在。"""
    file_path = Path("data") / "ccb_601939_backtest.csv"
    assert file_path.exists(), "请先运行 python backtest.py"


def test_backtest_data_is_valid():
    """检查回测结果的基本数据是否正常。"""
    file_path = Path("data") / "ccb_601939_backtest.csv"
    assert file_path.exists(), "请先运行 python backtest.py"

    df = pd.read_csv(file_path)

    required_columns = [
        "date",
        "open",
        "close",
        "signal",
        "trade",
        "position",
        "strategy_return",
        "strategy_equity",
        "buy_hold_equity",
    ]

    for column in required_columns:
        assert column in df.columns, f"缺少字段：{column}"

    assert len(df) > 0, "回测数据不能为空"
    assert df["date"].notna().all(), "日期存在缺失"
    assert df["close"].gt(0).all(), "收盘价必须大于 0"
    assert df["strategy_equity"].gt(0).all(), "策略净值必须大于 0"


def test_trade_counts_are_consistent():
    """检查买卖交易记录是否合理。"""
    file_path = Path("data") / "ccb_601939_backtest.csv"
    df = pd.read_csv(file_path)

    buy_count = (df["trade"] == "BUY").sum()
    sell_count = (df["trade"] == "SELL").sum()

    assert buy_count > 0, "没有买入记录"
    assert sell_count > 0, "没有卖出记录"
    assert buy_count >= sell_count, "卖出次数多于买入次数"


def test_equity_starts_at_one():
    """检查策略净值的初始值是否为 1。"""
    file_path = Path("data") / "ccb_601939_backtest.csv"
    df = pd.read_csv(file_path)

    assert abs(df["strategy_equity"].iloc[0] - 1.0) < 1e-9
