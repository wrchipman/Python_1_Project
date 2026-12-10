tally = {"tea": 3, "coffee": 2, "juice": 1, "soda": 0, "water": 0}

tally.update({"coffee": 5, "milk": 2})
print(tally.pop("juice"))
print(tally.pop("lemonade", 0))

for option in list(tally.keys()):
    if tally[option] == 0:
        tally.pop(option)

print(tally)
