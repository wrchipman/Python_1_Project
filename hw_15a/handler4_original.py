try:
    people = int(input("How many people? "))
    each = 24 // people
    print(f"{each} cookies each.")
except ValueError:
    print("Please type a whole number.")
