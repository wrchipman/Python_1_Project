# Part 1: skip multiples of 4
for number in range(1, 21):
    if number % 4 == 0:
        continue
    print(number)

# Part 2: first number divisible by 3 and 7
for number in range(1, 100):
    if number % 3 == 0 and number % 7 == 0:
        print(number)
        break
