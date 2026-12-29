n = int(input())
stock = {}

for _ in range(n):
    action, item, quantity = input().split()
    quantity = int(quantity)

    if action == "BUY":
        stock[item] = stock.get(item, 0) + quantity
    elif stock.get(item, 0) >= quantity:
        stock[item] -= quantity
    else:
        print(f"Not enough {item}")

for item in sorted(stock):
    print(f"{item}: {stock[item]}")
