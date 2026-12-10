tip_percent = 20

pizzas = int(input("How many pizzas? "))
price = int(input("Price of one pizza? "))
people = int(input("How many people? "))

subtotal = pizzas * price
tip = subtotal * tip_percent / 100
total = subtotal
total += tip
each_pays = round(total / people, 2)
whole_each = pizzas // people
left_over = pizzas % people

print("=" * 20)
print("Pizza Night")
print(f"Subtotal: {subtotal}")
print(f"Tip: {tip}")
print(f"Total: {total}")
print(f"Each pays: {each_pays}")
print(f"Whole pizzas each: {whole_each}")
print(f"Pizzas left over: {left_over}")
print("=" * 20)
