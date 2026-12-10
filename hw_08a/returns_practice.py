def with_tax(price):
    return round(price + price * 8 / 100, 2)


def percent_of(part, whole):
    return round(part / whole * 100)


def print_line(label, amount):
    print(f"{label}: ${amount}")


taxed = with_tax(20)
print(taxed)
print(percent_of(9, 12))
print_line("Tea", with_tax(10))
