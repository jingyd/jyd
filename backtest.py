
import pandas as pd
from pathlib import Path



def simulate_backtest(df):
    """对传入的行情和信号数据执行回测，返回带有回测结果的 DataFrame。"""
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

        if previous_signal == 1 and not holding:
            daily_return = today_close / today_open - 1
            holding = True
            df.loc[i, "trade"] = "BUY"

        elif previous_signal == -1 and holding:
            daily_return = today_open / previous_close - 1
            holding = False
            df.loc[i, "trade"] = "SELL"

        elif holding:
            daily_return = today_close / previous_close - 1

        equity *= 1 + daily_return

        df.loc[i, "position"] = int(holding)
        df.loc[i, "strategy_return"] = daily_return
        df.loc[i, "strategy_equity"] = equity

    return df

def run_backtest():
    # 1. 读取行情数据和均线信号
    file_path = Path("data") / "ccb_601939_signals.csv"
    df = pd.read_csv(file_path)

    # 2. 生成交易信号
    # 1 = 金叉买入，-1 = 死叉卖出，0 = 无信号
    df["signal"] = 0
    df.loc[df["golden_cross"], "signal"] = 1
    df.loc[df["death_cross"], "signal"] = -1

        # 3. 调用独立的回测函数
    df = simulate_backtest(df)

    # 获取最终净值
    equity = df["strategy_equity"].iloc[-1]

    # 获取最终持仓状态
    holding = bool(df["position"].iloc[-1])
    # 9. 计算买入并持有基准
    # 这是从第一天收盘价到最后一天收盘价的价格变化
    df["buy_hold_equity"] = df["close"] / df["close"].iloc[0]

    strategy_return = equity - 1
    buy_hold_return = df["buy_hold_equity"].iloc[-1] - 1

    # 10. 输出结果
    print("===== 回测结果（初步版本） =====")
    print("股票：建设银行（601939）")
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
            ["date", "open", "close", "signal",
             "trade", "position", "strategy_return",
             "strategy_equity"]
        ].tail(10).round(4).to_string(index=False)
    )

    # 11. 保存回测结果
    output_path = Path("data") / "ccb_601939_backtest.csv"
    df.to_csv(output_path, index=False, encoding="utf-8-sig")

    print("\n回测结果已保存：", output_path.resolve())


if __name__ == "__main__":
    run_backtest()
