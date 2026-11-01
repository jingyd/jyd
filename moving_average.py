
import pandas as pd
from pathlib import Path


# 项目根目录：当前 Python 文件所在的目录
PROJECT_ROOT = Path(__file__).resolve().parent

# 数据目录
DATA_DIR = PROJECT_ROOT / "data"


def calculate_moving_averages(df):
    """计算 5 日和 20 日移动平均线。"""
    df = df.copy()

    df["MA5"] = df["close"].rolling(window=5).mean()
    df["MA20"] = df["close"].rolling(window=20).mean()

    return df


def run_moving_average():
    """读取离线行情数据，计算均线并保存结果。"""

    # 1. 读取原始行情数据
    file_path = DATA_DIR / "ccb_601939.csv"

    if not file_path.exists():
        raise FileNotFoundError(
            f"找不到行情数据文件：{file_path}\n"
            "请先运行 download_data.py 获取并保存离线数据。"
        )

    df = pd.read_csv(file_path)

    if df.empty:
        raise ValueError("行情数据文件为空，无法计算移动平均线。")

    if "close" not in df.columns:
        raise ValueError("行情数据缺少 close 收盘价字段。")

    # 2. 计算移动平均线
    df = calculate_moving_averages(df)

    # 3. 显示最后 10 个交易日
    print("===== 最近 10 个交易日的移动平均线 =====")

    print(
        df[["date", "close", "MA5", "MA20"]]
        .tail(10)
        .round(3)
        .to_string(index=False)
    )

    # 4. 检查均线空值
    print("\n===== 均线空值检查 =====")
    print("MA5 空值数量：", df["MA5"].isnull().sum())
    print("MA20 空值数量：", df["MA20"].isnull().sum())

    # 5. 保存均线数据
    output_path = DATA_DIR / "ccb_601939_ma.csv"

    df.to_csv(
        output_path,
        index=False,
        encoding="utf-8-sig",
    )

    print("\n均线计算完成！")
    print("保存位置：", output_path)


if __name__ == "__main__":
    run_moving_average()
