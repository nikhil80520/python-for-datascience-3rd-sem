prices = {"apple": 50, "banana": 20, "mango": 80}
item, price = max(prices.items(), key=lambda item: item[1])
print(f"Most expensive item: {item} ({price})")
