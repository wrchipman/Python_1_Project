# Bug 1: sizes should be a tuple holding one size
# Wrong result: ("small") is a string, so len() gave 5.
sizes = ("small",)
print(len(sizes))

# Bug 2: change the price in drink to 4.75
drink = ("latte", "oat", 4.50)
# TypeError: a tuple does not allow item assignment.
drink = (drink[0], drink[1], 4.75)
print(drink)

# Bug 3: unpack all three values
# ValueError: too many values to unpack.
name, milk, price = ("latte", "oat", 4.50)
print(name, milk, price)

# Bug 4: add "tea" to the order
order = ("latte", "mocha")
# AttributeError: tuples have no append().
order = order + ("tea",)
print(order)
