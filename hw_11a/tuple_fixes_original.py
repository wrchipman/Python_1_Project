# Bug 1: sizes should be a tuple holding one size
sizes = ("small")
print(len(sizes))

# Bug 2: change the price in drink to 4.75
drink = ("latte", "oat", 4.50)
drink[2] = 4.75
print(drink)

# Bug 3: unpack all three values
name, milk = ("latte", "oat", 4.50)
print(name, milk, price)

# Bug 4: add "tea" to the order
order = ("latte", "mocha")
order.append("tea")
print(order)
