# Bug 1: this should hold three different fruits
# The repeated "apple" key replaced the first one, leaving only two fruits.
prices = {"apple": 3, "pear": 4, "plum": 5}
print(len(prices))

# Bug 2: the key should be a pair of places
# A list can't be a key because it can change. Use a tuple.
minutes = {("home", "work"): 25}
print(minutes[("home", "work")])

# Bug 3: not every item has a discount
# Brackets raise KeyError for a missing key. get() takes a default.
discounts = {"tea": 10}
print(discounts.get("coffee", 0))

# Bug 4: every price should go up by 1
# Changing the loop variable left the dictionary alone. Assign through the key.
menu = {"soup": 4, "pie": 6}
for item, price in menu.items():
    menu[item] = price + 1
print(menu["soup"])
