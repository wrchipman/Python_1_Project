# Break 1: NameError, line 2, nothing printed first, the print ran before the name was assigned.
# Break 2: NameError, line 5, one line printed first, capital letters make it a different name.
# Break 3: no error, everything printed, the misspelling made a new variable and left shop_name unchanged.
# All three breaks are undone below.
# This program describes a small bike shop.
# It shows variables, reassignment, and a saved copy.
shop_name = "Spoke and Chain"
featured_bike = "road bike"
mechanic_name = "Rosa"
print(shop_name)
print(featured_bike)
print(mechanic_name)

shop_name = "Spoke and Chain Cyclery"
print(shop_name)

# Save the old bike first, because the sign still has to mention last week's.
last_week_bike = featured_bike
featured_bike = "touring bike"
print(last_week_bike)
