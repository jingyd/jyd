
# 模拟每天收盘后产生的交易信号
dates = ["周一", "周二", "周三", "周四", "周五"]

signals = [
    "无信号",
    "无信号",
    "金叉",
    "无信号",
    "死叉"
]

for i in range(len(dates)):
    print(dates[i], "收盘后信号：", signals[i])

    # 如果今天产生信号，下一交易日执行
    if signals[i] != "无信号":
        if i + 1 < len(dates):
            print("  计划执行日期：", dates[i + 1])
        else:
            print("  没有下一交易日数据，暂不执行")
