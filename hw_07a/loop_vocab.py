# while loop: repeats as long as its condition is True.
fuel = 2
while fuel > 0:
    fuel -= 1

# loop condition: the test checked before every pass.
count = 0
while count < 3:
    count += 1

# break: leaves the loop at once.
for page in range(10):
    if page == 2:
        break

# continue: skips to the next pass.
for page in range(3):
    if page == 1:
        continue
    print(page)

# infinite loop: a condition that never turns False.
# while True:
#     print("still going")
