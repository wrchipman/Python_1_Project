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
