# Program 1: FileNotFoundError is a kind of OSError, so OSError caught it first.
try:
    with open("menu.txt") as menu_file:
        first_item = menu_file.readline()
except FileNotFoundError:
    print("No menu yet. Starting a new one.")
except OSError:
    print("The menu can't be opened.")

# Program 2: the bare except hid a NameError caused by the typo pricee.
price = 4
try:
    cups = int(input("How many cups? "))
    print(f"That's {cups * price} dollars.")
except ValueError:
    print("Please type a whole number.")

# Program 3: after a failed conversion, cups was never created.
try:
    cups = int(input("How many cups? "))
except ValueError:
    print("That's not a whole number.")
    cups = 0
print(f"Brewing {cups} cups.")

# Program 4: typing 0 raised ZeroDivisionError, which nothing handled.
try:
    people = int(input("How many people? "))
    each = 24 // people
    print(f"{each} cookies each.")
except ValueError:
    print("Please type a whole number.")
except ZeroDivisionError:
    print("You need at least one person.")
