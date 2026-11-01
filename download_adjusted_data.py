
import akshare as ak
from pathlib import Path

# ==============================
# 项目路径
# ==============================

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"
OUTPUT_PATH = DATA_DIR / "ccb_601939_qfq.csv"

# ==============================
# 下载参数
# ==============================

SYMBOL = "601939"
START_DATE = "20230101"
END_DATE = "20261028"


def download_adjusted_data():
    """下载建设银行前复权日线行情，并保存为独立 CSV 文件。"""

    print("开始下载建设银行前复权行情……")

    try:
        df = ak.stock_zh_a_hist(
            symbol=SYMBOL,
            period="daily",
            start_date=START_DATE,
            end_date=END_DATE,
            adjust="qfq"
        )
    except Exception as error:
        raise RuntimeError(
            f"前复权行情下载失败，请检查网络或 AKShare 数据接口。"
            f"原始错误：{error}"
        ) from error

    # 检查数据
    if df is None or df.empty:
        raise ValueError("没有获取到前复权行情数据，请检查网络或数据接口。")

    # 检查必要字段
    required_columns = ["日期", "开盘", "最高", "最低", "收盘", "成交量"]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"前复权行情缺少必要字段：{missing_columns}"
        )

    # 保留回测需要的字段
    df = df[required_columns].copy()

    # 统一列名
    df.columns = [
        "date", "open", "high", "low", "close", "volume"
    ]

    # 统一日期格式
    df["date"] = df["date"].astype(str)

    # 按日期升序排列
    df = df.sort_values("date").reset_index(drop=True)

    # 检查重复日期
    if df["date"].duplicated().any():
        raise ValueError("前复权行情存在重复日期，请检查数据来源。")

    # 创建 data 文件夹
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # 保存独立文件，不覆盖未复权行情
    df.to_csv(
        OUTPUT_PATH,
        index=False,
        encoding="utf-8-sig"
    )

    print("\n前复权行情下载成功！")
    print("股票：建设银行（601939）")
    print("数据行数：", len(df))
    print("开始日期：", df["date"].min())
    print("结束日期：", df["date"].max())
    print("保存位置：", OUTPUT_PATH)
    print("\n数据预览：")
    print(df.head())


if __name__ == "__main__":
    download_adjusted_data()
