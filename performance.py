
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import math


def calculate_metrics(returns, equity):
    """根据每日收益率和累计净值计算风险收益指标。"""

    # 年化收益率：将整个区间的收益换算为一年
    periods = max(len(equity) - 1, 1)
    annual_return = equity.iloc[-1] ** (252 / periods) - 1

    # 年化波动率：衡量每日收益波动的大小
    annual_volatility = returns.std(ddof=1) * math.sqrt(252)

    # 夏普比率：这里暂时假设无风险利率为 0
    if returns.std(ddof=1) == 0 or pd.isna(returns.std(ddof=1)):
        sharpe = float("nan")
    else:
        sharpe = returns.mean() / returns.std(ddof=1) * math.sqrt(252)

    # 最大回撤：净值从历史最高点下跌的最大幅度
    running_max = equity.cummax()
    drawdown = equity / running_max - 1
    max_drawdown = drawdown.min()

    return annual_return, annual_volatility, sharpe, max_drawdown


def main():
    # 读取上一阶段的回测结果
    file_path = Path("data") / "ccb_601939_backtest.csv"
    df = pd.read_csv(file_path)

    # 确保收益和净值列是数值类型
    df["strategy_return"] = pd.to_numeric(
        df["strategy_return"], errors="raise"
    )
    df["strategy_equity"] = pd.to_numeric(
        df["strategy_equity"], errors="raise"
    )

    # 计算买入并持有的每日收益率
    df["buy_hold_return"] = df["close"].pct_change().fillna(0)

    # 计算策略风险收益指标
    strategy_metrics = calculate_metrics(
        df["strategy_return"],
        df["strategy_equity"]
    )

    # 计算买入并持有风险收益指标
    buy_hold_metrics = calculate_metrics(
        df["buy_hold_return"],
        df["buy_hold_equity"]
    )

    # 打印比较结果
    print("===== 风险收益指标比较 =====")
    print("指标                         双均线策略       买入并持有")
    print("-" * 58)

    labels = [
        "年化收益率",
        "年化波动率",
        "夏普比率",
        "最大回撤",
    ]

   
    for label, strategy_value, benchmark_value in zip(
        labels, strategy_metrics, buy_hold_metrics
    ):
        if label == "夏普比率":
            # 夏普比率是普通数字，不是百分比
            strategy_text = f"{strategy_value:.2f}"
            benchmark_text = f"{benchmark_value:.2f}"
        else:
            # 其他三个指标以百分比显示
            strategy_text = f"{strategy_value:.2%}"
            benchmark_text = f"{benchmark_value:.2%}"

        print(
            f"{label:<20}"
            f"{strategy_text:>14}"
            f"{benchmark_text:>16}"
        )


    # 保存每日净值曲线数据
    output_csv = Path("data") / "ccb_601939_performance.csv"
    df.to_csv(output_csv, index=False, encoding="utf-8-sig")

    # 绘制策略和基准的累计净值曲线
    plt.figure(figsize=(12, 6))
    plt.plot(
        df["date"],
        df["strategy_equity"],
        label="MA5 / MA20 Strategy"
    )
    plt.plot(
        df["date"],
        df["buy_hold_equity"],
        label="Buy and Hold"
    )

    plt.title("CCB 601939 - Equity Curve")
    plt.xlabel("Date")
    plt.ylabel("Equity (Initial = 1.0)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()

    output_png = Path("data") / "equity_curve.png"
    plt.savefig(output_png, dpi=150)
    plt.close()

    print("\n每日指标数据已保存：", output_csv.resolve())
    print("净值曲线图片已保存：", output_png.resolve())


if __name__ == "__main__":
    main()
