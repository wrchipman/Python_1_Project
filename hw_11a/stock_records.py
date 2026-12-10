stock = [("tea", 12, 3.50), ("rice", 5, 2.25), ("salt", 30, 0.80)]


def restock(record, amount):
    name, quantity, price = record
    return name, quantity + amount, price


for name, quantity, price in stock:
    print(f"{name}: {quantity} at {price}")

stock[0] = restock(stock[0], 8)

for name, quantity, price in stock:
    print(f"{name}: {quantity} at {price}")

print(type(restock(stock[1], 1)))
