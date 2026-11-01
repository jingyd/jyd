
def calculate_trade(buy_price, sell_price, shares):
    """
    计算单笔交易的盈亏和收益率。

    参数：
        buy_price: 买入价格
        sell_price: 卖出价格
        shares: 交易股数

    返回：
        profit: 交易盈亏金额
        return_rate: 交易收益率（百分比）

    注意：
        当前计算未考虑手续费、印花税和滑点。
    """

    # 检查输入参数
    if buy_price <= 0:
        raise ValueError("买入价格必须大于 0。")

    if sell_price < 0:
        raise ValueError("卖出价格不能小于 0。")

    if shares <= 0:
        raise ValueError("交易股数必须大于 0。")

    # 计算买入金额和卖出金额
    buy_amount = buy_price * shares
    sell_amount = sell_price * shares

    # 计算盈亏金额
    profit = sell_amount - buy_amount

    # 计算收益率
    return_rate = profit / buy_amount * 100

    return profit, return_rate
