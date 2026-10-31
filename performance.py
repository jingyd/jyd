
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from pathlib import Path
import math


def calculate_metrics(returns, equity):
    """根据每日收益率和累计净值计算风险收益指标。"""

    periods = max(len(equity) - 1, 1)
    annual_return = equity.iloc[-1] ** (252 / periods) - 1

    annual_volatility = returns.std(ddof=1) * math.sqrt(252)

    daily_std = returns.std(ddof=1)
    if daily_std == 0 or pd.isna(daily_std):
        sharpe = float("nan")
    else:
        sharpe = returns.mean() / daily_std * math.sqrt(252)

    running_max = equity.cummax()
    drawdown = equity / running_max - 1
    max_drawdown = drawdown.min()

    return annual_return, annual_volatility, sharpe, max_drawdown


def main():
    # 读取回测结果
    file_path = Path("data") / "ccb_601939_backtest.csv"
    df = pd.read_csv(file_path)

    # 转换数据类型
    df["date"] = pd.to_datetime(df["date"])
    df["strategy_return"] = pd.to_numeric(
        df["strategy_return"], errors="raise"
    )
    df["strategy_equity"] = pd.to_numeric(
        df["strategy_equity"], errors="raise"
    )
    df["buy_hold_equity"] = pd.to_numeric(
        df["buy_hold_equity"], errors="raise"
    )
    df["buy_hold_return"] = df["close"].pct_change().fillna(0)

    # 计算风险收益指标
    strategy_metrics = calculate_metrics(
        df["strategy_return"],
        df["strategy_equity"]
    )

    buy_hold_metrics = calculate_metrics(
        df["buy_hold_return"],
        df["buy_hold_equity"]
    )

    # 打印指标比较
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
            strategy_text = f"{strategy_value:.2f}"
            benchmark_text = f"{benchmark_value:.2f}"
        else:
            strategy_text = f"{strategy_value:.2%}"
            benchmark_text = f"{benchmark_value:.2%}"

        print(
            f"{label:<20}"
            f"{strategy_text:>14}"
            f"{benchmark_text:>16}"
        )

    # 保存每日绩效数据
    output_csv = Path("data") / "ccb_601939_performance.csv"
    df.to_csv(output_csv, index=False, encoding="utf-8-sig")

    # 绘制净值曲线
    fig, ax = plt.subplots(figsize=(13, 6.5))

    ax.plot(
        df["date"],
        df["strategy_equity"],
        label="MA5 / MA20 Strategy",
        linewidth=1.8
    )

    ax.plot(
        df["date"],
        df["buy_hold_equity"],
        label="Buy and Hold",
        linewidth=1.8
    )

    # 标注最终净值
    strategy_final = df["strategy_equity"].iloc[-1]
    buy_hold_final = df["buy_hold_equity"].iloc[-1]

    ax.annotate(
        f"{strategy_final:.2f}",
        xy=(df["date"].iloc[-1], strategy_final),
        xytext=(8, 0),
        textcoords="offset points",
        va="center"
    )

    ax.annotate(
        f"{buy_hold_final:.2f}",
        xy=(df["date"].iloc[-1], buy_hold_final),
        xytext=(8, 0),
        textcoords="offset points",
        va="center"
    )

    ax.set_title(
        "CCB 601939 - Equity Curve",
        fontsize=15,
        pad=14
    )
    ax.set_xlabel("Date")
    ax.set_ylabel("Equity (Initial = 1.0)")

    # 每三个月显示一个日期刻度，避免拥挤
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))

    ax.legend(loc="upper left")
    ax.grid(axis="y", alpha=0.25)

    fig.autofmt_xdate(rotation=30)
    fig.tight_layout()

    # 保存高清图片
    output_png = Path("data") / "equity_curve.png"
    fig.savefig(
        output_png,
        dpi=200,
        bbox_inches="tight"
    )
    plt.close(fig)

    print("\n每日指标数据已保存：", output_csv.resolve())
    print("净值曲线图片已保存：", output_png.resolve())


if __name__ == "__main__":
    main()
