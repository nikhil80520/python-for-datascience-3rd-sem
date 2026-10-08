prices = {"apple": 50, "banana": 20, "mango": 80}
sorted_items = sorted(prices.items(), key=lambda item: item[1], reverse=True)
print(sorted_items)
