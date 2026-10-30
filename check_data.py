import pandas as pd
from pathlib import Path

# 读取行情数据
file_path = Path("data") / "ccb_601939.csv"
df = pd.read_csv(file_path)

print("===== 数据基本信息 =====")
print("数据行数：", len(df))
print("列名：", list(df.columns))

# 检查缺失值
print("\n===== 缺失值检查 =====")
print(df.isnull().sum())

# 检查重复日期
print("\n===== 日期检查 =====")
print("重复日期数量：", df["date"].duplicated().sum())
print("日期是否按升序排列：", df["date"].is_monotonic_increasing)

# 检查收盘价
print("\n===== 收盘价检查 =====")
print("收盘价小于等于 0 的数量：", (df["close"] <= 0).sum())
print("收盘价最小值：", df["close"].min())
print("收盘价最大值：", df["close"].max())

print("\n===== 检查完成 =====")