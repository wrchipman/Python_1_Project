def print_banner(title):
    border = "=" * 20
    print(border)
    print(title)
    print(border)


def print_line(label, amount):
    print(f"{label}: ${amount}")


print_banner("Cafe")
print_line("Tea", 3)
print_line("Scone", 4)
print_line("Juice", 5)
