import akshare as ak
from pathlib import Path

# 建设银行 A 股代码
symbol = "601939"

# 下载前复权日线行情
df = ak.stock_zh_a_hist(
    symbol=symbol,
    period="daily",
    start_date="20230101",
    end_date="20261028",
    adjust="qfq"
)

if df.empty:
    raise ValueError("没有获取到前复权行情数据，请检查网络或数据接口。")

# 保留回测需要的字段
df = df[["日期", "开盘", "最高", "最低", "收盘", "成交量"]].copy()

# 统一列名
df.columns = ["date", "open", "high", "low", "close", "volume"]

# 统一日期格式
df["date"] = df["date"].astype(str)

# 保存为独立文件，不覆盖原始行情
output_path = Path("data") / "ccb_601939_qfq.csv"
output_path.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_path, index=False, encoding="utf-8-sig")

print("前复权行情下载成功！")
print("股票：建设银行（601939）")
print("数据行数：", len(df))
print("开始日期：", df["date"].min())
print("结束日期：", df["date"].max())
print("保存位置：", output_path.resolve())
print(df.head())