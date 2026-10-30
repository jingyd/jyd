import pandas as pd
from pathlib import Path

# 读取建设银行历史行情
file_path = Path("data") / "ccb_601939.csv"
df = pd.read_csv(file_path)

# 计算 5 日和 20 日移动平均线
df["MA5"] = df["close"].rolling(window=5).mean()
df["MA20"] = df["close"].rolling(window=20).mean()

# 显示最后 10 个交易日
print("===== 最近 10 个交易日的移动平均线 =====")
print(df[["date", "close", "MA5", "MA20"]].tail(10).round(3).to_string(index=False))

# 检查均线前期是否存在空值
print("\n===== 均线空值检查 =====")
print("MA5 空值数量：", df["MA5"].isnull().sum())
print("MA20 空值数量：", df["MA20"].isnull().sum())

# 保存带均线的数据
output_path = Path("data") / "ccb_601939_ma.csv"
df.to_csv(output_path, index=False, encoding="utf-8-sig")

print("\n均线计算完成！")
print("保存位置：", output_path.resolve())