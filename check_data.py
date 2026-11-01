
import pandas as pd
from pathlib import Path

# ==============================
# 项目路径
# ==============================

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_FILE = PROJECT_ROOT / "data" / "ccb_601939.csv"

# ==============================
# 数据检查
# ==============================

def check_data():
    """检查建设银行本地行情数据的完整性和基本质量。"""

    print("===== 建设银行行情数据质量检查 =====")

    # 检查文件是否存在
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"行情文件不存在：{DATA_FILE}"
        )

    # 读取本地 CSV
    df = pd.read_csv(DATA_FILE)

    if df.empty:
        raise ValueError("行情文件为空。")

    print("\n===== 数据基本信息 =====")
    print("文件位置：", DATA_FILE)
    print("数据行数：", len(df))
    print("列名：", list(df.columns))

    # 检查必要字段
    required_columns = [
        "date", "open", "high", "low", "close", "volume"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"数据缺少必要字段：{missing_columns}"
        )

    # 检查缺失值
    print("\n===== 缺失值检查 =====")
    missing_values = df[required_columns].isnull().sum()
    print(missing_values)

    if missing_values.sum() > 0:
        raise ValueError("行情数据存在缺失值。")

    # 检查日期
    print("\n===== 日期检查 =====")

    df["date"] = pd.to_datetime(
        df["date"],
        errors="coerce"
    )

    if df["date"].isnull().any():
        raise ValueError("日期字段存在无法识别的日期。")

    duplicate_count = df["date"].duplicated().sum()
    ascending = df["date"].is_monotonic_increasing

    print("重复日期数量：", duplicate_count)
    print("日期是否按升序排列：", ascending)
    print("开始日期：", df["date"].min().date())
    print("结束日期：", df["date"].max().date())

    if duplicate_count > 0:
        raise ValueError("行情数据存在重复日期。")

    if not ascending:
        raise ValueError("日期没有按升序排列。")

    # 检查数值字段
    print("\n===== 数值字段检查 =====")

    numeric_columns = [
        "open", "high", "low", "close", "volume"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    if df[numeric_columns].isnull().any().any():
        raise ValueError("数值字段存在非数字或缺失数据。")

    # 检查价格
    print("\n===== 价格检查 =====")

    price_columns = ["open", "high", "low", "close"]

    non_positive_prices = (
        df[price_columns] <= 0
    ).any(axis=1).sum()

    print("存在非正价格的记录数：", non_positive_prices)
    print("收盘价最小值：", df["close"].min())
    print("收盘价最大值：", df["close"].max())

    if non_positive_prices > 0:
        raise ValueError("行情数据存在小于或等于 0 的价格。")

    # 检查成交量
    negative_volume_count = (df["volume"] < 0).sum()

    print("\n===== 成交量检查 =====")
    print("负成交量记录数：", negative_volume_count)

    if negative_volume_count > 0:
        raise ValueError("行情数据存在负成交量。")

    print("\n检查通过：行情数据基本质量正常。")


if __name__ == "__main__":
    check_data()
