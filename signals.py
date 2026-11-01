
import pandas as pd
from pathlib import Path


# 项目根目录：当前 Python 文件所在的目录
PROJECT_ROOT = Path(__file__).resolve().parent

# 数据目录
DATA_DIR = PROJECT_ROOT / "data"


def generate_signals(df):
    """
    根据 MA5 和 MA20 生成金叉、死叉信号。

    金叉：前一日 MA5 <= MA20，今日 MA5 > MA20。
    死叉：前一日 MA5 >= MA20，今日 MA5 < MA20。
    """
    df = df.copy()

    required_columns = ["MA5", "MA20"]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"均线数据缺少必要字段：{missing_columns}"
        )

    # 前一交易日的均线
    df["MA5_prev"] = df["MA5"].shift(1)
    df["MA20_prev"] = df["MA20"].shift(1)

    # 金叉：昨天 MA5 <= MA20，今天 MA5 > MA20
    df["golden_cross"] = (
        (df["MA5_prev"] <= df["MA20_prev"])
        & (df["MA5"] > df["MA20"])
    )

    # 死叉：昨天 MA5 >= MA20，今天 MA5 < MA20
    df["death_cross"] = (
        (df["MA5_prev"] >= df["MA20_prev"])
        & (df["MA5"] < df["MA20"])
    )

    return df


def run_signal_generation():
    """读取均线数据，生成交易信号并保存结果。"""

    # 1. 读取离线均线数据
    file_path = DATA_DIR / "ccb_601939_ma.csv"

    if not file_path.exists():
        raise FileNotFoundError(
            f"找不到均线数据文件：{file_path}\n"
            "请先运行 moving_average.py。"
        )

    df = pd.read_csv(file_path)

    if df.empty:
        raise ValueError("均线数据文件为空，无法生成交易信号。")

    # 2. 生成金叉、死叉信号
    df = generate_signals(df)

    # 3. 筛选发生信号的日期
    signals = df[
        df["golden_cross"] | df["death_cross"]
    ]

    print("===== 金叉、死叉信号 =====")

    if signals.empty:
        print("当前数据中没有检测到金叉或死叉。")
    else:
        print(
            signals[
                [
                    "date",
                    "close",
                    "MA5",
                    "MA20",
                    "golden_cross",
                    "death_cross",
                ]
            ].round(3).to_string(index=False)
        )

    # 4. 输出信号次数
    print("\n金叉次数：", int(df["golden_cross"].sum()))
    print("死叉次数：", int(df["death_cross"].sum()))

    # 5. 保存信号数据
    output_path = DATA_DIR / "ccb_601939_signals.csv"

    df.to_csv(
        output_path,
        index=False,
        encoding="utf-8-sig",
    )

    print("\n信号计算完成！")
    print("保存位置：", output_path)


if __name__ == "__main__":
    run_signal_generation()
