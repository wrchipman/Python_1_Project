# The function is copied from the homework. The four calls were added to compare output.
def print_invoice(hours, rate):
    if hours < 1:
        print("Hours must be at least 1.")
        return
    fee = hours * rate
    if hours > 40:
        fee = fee - fee * 10 / 100
    if rate > 100:
        fee = fee - fee * 5 / 100
    print("Hours:", hours)
    print("Fee:", fee)

print_invoice(50, 20)
print_invoice(10, 150)
print_invoice(50, 150)
print_invoice(0, 20)
