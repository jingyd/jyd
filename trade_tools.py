def calculate_trade(buy_price, sell_price, shares):
    buy_amount = buy_price * shares
    sell_amount = sell_price * shares

    profit = sell_amount - buy_amount
    return_rate = profit / buy_amount * 100

    return profit, return_rate