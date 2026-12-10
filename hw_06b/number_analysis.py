even_count = 0
odd_count = 0
even_sum = 0
odd_sum = 0

for number in range(1, 21):
    if number % 2 == 0:
        even_count += 1
        even_sum += number
    else:
        odd_count += 1
        odd_sum += number

print(f"Even numbers: {even_count}, sum {even_sum}")
print(f"Odd numbers: {odd_count}, sum {odd_sum}")
