import pandas as pd
from pathlib import Path

# 读取已经计算好均线的数据
file_path = Path("data") / "ccb_601939_ma.csv"
df = pd.read_csv(file_path)

# 前一天的均线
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

# 只查看发生信号的日期
signals = df[df["golden_cross"] | df["death_cross"]]

print("===== 金叉、死叉信号 =====")

if signals.empty:
    print("当前数据中没有检测到金叉或死叉。")
else:
    print(
        signals[
            ["date", "close", "MA5", "MA20",
             "golden_cross", "death_cross"]
        ].round(3).to_string(index=False)
    )

print("\n金叉次数：", int(df["golden_cross"].sum()))
print("死叉次数：", int(df["death_cross"].sum()))

# 保存信号数据
output_path = Path("data") / "ccb_601939_signals.csv"
df.to_csv(output_path, index=False, encoding="utf-8-sig")

print("\n信号计算完成！")
print("保存位置：", output_path.resolve())