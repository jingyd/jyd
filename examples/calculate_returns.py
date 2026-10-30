
import pandas as pd
from pathlib import Path

# 读取回测基础数据
file_path = Path("data") / "ccb_601939_backtest.csv"
df = pd.read_csv(file_path)

# 1. 计算股票每日收盘价收益率
# 例如：昨天收盘 10 元，今天收盘 10.2 元，收益率为 2%
df["stock_return"] = df["close"].pct_change().fillna(0)

# 2. position 已经延后一天
# 这里再使用前一天记录的持仓，表示在当天价格变化发生前已持有股票
df["strategy_position"] = df["position"].shift(1).fillna(0)

# 3. 计算策略每日收益率
df["strategy_return"] = (
    df["strategy_position"] * df["stock_return"]
)

# 4. 计算股票买入并持有的累计收益
df["buy_hold_equity"] = (1 + df["stock_return"]).cumprod()

# 5. 计算策略累计净值
df["strategy_equity"] = (1 + df["strategy_return"]).cumprod()

# 6. 输出汇总信息
strategy_total_return = df["strategy_equity"].iloc[-1] - 1
buy_hold_total_return = df["buy_hold_equity"].iloc[-1] - 1

print("===== 收益计算结果（简化模型） =====")
print(f"策略累计收益率：{strategy_total_return:.2%}")
print(f"买入并持有累计收益率：{buy_hold_total_return:.2%}")

print("\n===== 最近 10 个交易日 =====")
print(
    df[
        ["date", "close", "strategy_position",
         "stock_return", "strategy_return", "strategy_equity"]
    ].tail(10).round(4).to_string(index=False)
)

# 7. 保存结果
output_path = Path("data") / "ccb_601939_returns.csv"
df.to_csv(output_path, index=False, encoding="utf-8-sig")

print("\n收益数据已保存：", output_path.resolve())
