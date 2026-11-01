
import akshare as ak
from pathlib import Path

# ==============================
# 项目路径
# ==============================

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"
OUTPUT_PATH = DATA_DIR / "ccb_601939.csv"

# ==============================
# 下载参数
# ==============================

# 建设银行 A 股代码
SYMBOL = "601939"

# 固定数据区间，便于复现本次回测
START_DATE = "20230101"
END_DATE = "20261028"


def download_data():
    """下载建设银行历史日线行情，并保存为本地 CSV 文件。"""

    print("开始下载建设银行历史行情……")

    try:
        df = ak.stock_zh_a_hist(
            symbol=SYMBOL,
            period="daily",
            start_date=START_DATE,
            end_date=END_DATE,
            adjust=""
        )
    except Exception as error:
        raise RuntimeError(
            f"行情下载失败，请检查网络或 AKShare 数据接口。原始错误：{error}"
        ) from error

    # 检查是否获取到数据
    if df is None or df.empty:
        raise ValueError("没有获取到行情数据，请检查网络或数据接口。")

    # 检查必要字段
    required_columns = ["日期", "开盘", "最高", "最低", "收盘", "成交量"]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"行情数据缺少必要字段：{missing_columns}"
        )

    # 只保留第一版回测需要的字段
    df = df[required_columns].copy()

    # 统一为英文列名
    df.columns = [
        "date", "open", "high", "low", "close", "volume"
    ]

    # 统一日期格式
    df["date"] = df["date"].astype(str)

    # 按日期升序排列
    df = df.sort_values("date").reset_index(drop=True)

    # 检查重复日期
    if df["date"].duplicated().any():
        raise ValueError("行情数据存在重复日期，请检查数据来源。")

    # 创建 data 文件夹
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # 保存本地 CSV 文件
    df.to_csv(
        OUTPUT_PATH,
        index=False,
        encoding="utf-8-sig"
    )

    print("\n数据下载成功！")
    print("股票：建设银行（601939）")
    print("数据行数：", len(df))
    print("开始日期：", df["date"].min())
    print("结束日期：", df["date"].max())
    print("保存位置：", OUTPUT_PATH)
    print("\n数据预览：")
    print(df.head())


if __name__ == "__main__":
    download_data()
