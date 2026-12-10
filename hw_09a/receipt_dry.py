def apply_tax(amount, percent):
    return amount + amount * percent / 100


def print_receipt(kind, amount):
    print(f"{kind}: {apply_tax(amount, 8)}")


# HR sets the staff meal rate, so it can change without touching catering.
def staff_meal_cost(items):
    return items * 4


# The catering manager sets this rate. Matching numbers today are a coincidence.
def catering_cost(items):
    return items * 4


print_receipt("Dine-in", 20)
print_receipt("Takeout", 50)
print(staff_meal_cost(3))
print(catering_cost(10))
