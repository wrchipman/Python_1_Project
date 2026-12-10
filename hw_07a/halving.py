amount = 1000.0
halvings = 0

while amount >= 1:
    amount = amount / 2
    halvings += 1

print(f"{halvings} halvings, final amount {amount}")
