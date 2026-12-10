# Bug 4: every price should go up by 1
menu = {"soup": 4, "pie": 6}
for item, price in menu.items():
    price = price + 1
print(menu["soup"])
