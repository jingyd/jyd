
import pandas as pd
from pathlib import Path


# 项目根目录：当前 Python 文件所在的目录
PROJECT_ROOT = Path(__file__).resolve().parent

# 数据目录
DATA_DIR = PROJECT_ROOT / "data"


def simulate_backtest(df):
    """
    对传入的行情和信号数据执行回测。

    交易规则：
    1. 前一交易日出现买入信号，今天开盘买入。
    2. 前一交易日出现卖出信号，今天开盘卖出。
    3. 持仓期间，按照每日收盘价计算收益。
    4. 返回包含交易记录和净值的 DataFrame。
    """
    df = df.copy()

    df["position"] = 0
    df["trade"] = ""
    df["strategy_return"] = 0.0
    df["strategy_equity"] = 1.0

    holding = False
    equity = 1.0

    for i in range(1, len(df)):
        previous_signal = df.loc[i - 1, "signal"]

        today_open = df.loc[i, "open"]
        today_close = df.loc[i, "close"]
        previous_close = df.loc[i - 1, "close"]

        daily_return = 0.0

        # 前一日发出买入信号，今天开盘买入
        if previous_signal == 1 and not holding:
            daily_return = today_close / today_open - 1
            holding = True
            df.loc[i, "trade"] = "BUY"

        # 前一日发出卖出信号，今天开盘卖出
        elif previous_signal == -1 and holding:
            daily_return = today_open / previous_close - 1
            holding = False
            df.loc[i, "trade"] = "SELL"

        # 如果继续持仓，计算前收盘到今收盘的收益
        elif holding:
            daily_return = today_close / previous_close - 1

        equity *= 1 + daily_return

        df.loc[i, "position"] = int(holding)
        df.loc[i, "strategy_return"] = daily_return
        df.loc[i, "strategy_equity"] = equity

    return df


def run_backtest():
    """读取信号数据、执行回测并保存结果。"""

    # 1. 检查数据文件是否存在
    file_path = DATA_DIR / "ccb_601939_signals.csv"

    if not file_path.exists():
        raise FileNotFoundError(
            f"找不到信号数据文件：{file_path}\n"
            "请先运行 moving_average.py 和 signals.py。"
        )

    # 2. 读取离线信号数据
    df = pd.read_csv(file_path)

    if df.empty:
        raise ValueError("信号数据文件为空，无法执行回测。")

    required_columns = [
        "date",
        "open",
        "close",
        "golden_cross",
        "death_cross",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"信号数据缺少必要字段：{missing_columns}"
        )

    # 3. 生成交易信号
    # 1 = 金叉买入，-1 = 死叉卖出，0 = 无信号
    df["signal"] = 0
    df.loc[df["golden_cross"], "signal"] = 1
    df.loc[df["death_cross"], "signal"] = -1

    # 4. 调用独立的回测函数
    df = simulate_backtest(df)

    # 5. 获取最终净值和持仓状态
    equity = df["strategy_equity"].iloc[-1]
    holding = bool(df["position"].iloc[-1])

    # 6. 计算买入并持有基准
    df["buy_hold_equity"] = (
        df["close"] / df["close"].iloc[0]
    )

    strategy_return = equity - 1
    buy_hold_return = df["buy_hold_equity"].iloc[-1] - 1

    # 7. 输出回测结果
    print("===== 回测结果 =====")
    print("股票：建设银行（601939.SH）")
    print("数据行数：", len(df))
    print("金叉次数：", int((df["signal"] == 1).sum()))
    print("死叉次数：", int((df["signal"] == -1).sum()))
    print("买入次数：", int((df["trade"] == "BUY").sum()))
    print("卖出次数：", int((df["trade"] == "SELL").sum()))
    print("最终持仓：", "持有股票" if holding else "空仓")
    print(f"策略累计收益率：{strategy_return:.2%}")
    print(f"买入并持有累计收益率：{buy_hold_return:.2%}")

    print("\n===== 最近 10 个交易日 =====")

    print(
        df[
            [
                "date",
                "open",
                "close",
                "signal",
                "trade",
                "position",
                "strategy_return",
                "strategy_equity",
            ]
        ].tail(10).round(4).to_string(index=False)
    )

    # 8. 保存回测结果
    output_path = DATA_DIR / "ccb_601939_backtest.csv"

    df.to_csv(
        output_path,
        index=False,
        encoding="utf-8-sig",
    )

    print("\n回测结果已保存：", output_path)


if __name__ == "__main__":
    run_backtest()
