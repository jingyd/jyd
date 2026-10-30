
import akshare as ak
from pathlib import Path

# 建设银行 A 股代码
symbol = "601939"

# 获取历史日线行情
df = ak.stock_zh_a_hist(
    symbol=symbol,
    period="daily",
    start_date="20230101",
    end_date="20261028",
    adjust=""
)

# 检查是否获取到数据
if df.empty:
    raise ValueError("没有获取到行情数据，请检查网络或数据接口。")

# 只保留第一版回测需要的字段
df = df[["日期", "开盘", "最高", "最低", "收盘", "成交量"]].copy()

# 统一为英文列名
df.columns = ["date", "open", "high", "low", "close", "volume"]

# 日期格式统一
df["date"] = df["date"].astype(str)

# 保存到项目的 data 文件夹
output_path = Path("data") / "ccb_601939.csv"
df.to_csv(output_path, index=False, encoding="utf-8-sig")

print("数据下载成功！")
print("股票：建设银行（601939）")
print("数据行数：", len(df))
print("开始日期：", df["date"].min())
print("结束日期：", df["date"].max())
print("保存位置：", output_path.resolve())
print(df.head())
