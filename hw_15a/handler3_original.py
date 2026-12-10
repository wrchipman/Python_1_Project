try:
    cups = int(input("How many cups? "))
except ValueError:
    print("That's not a whole number.")
print(f"Brewing {cups} cups.")
