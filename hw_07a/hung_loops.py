# Loop 1: no update
tank = 0
while tank < 100:
    print("Filling")
    tank += 20

# Loop 2: wrong direction
temperature = 20
while temperature < 50:
    temperature += 5
print(temperature)

# Loop 3: wrong size
level = 100
while level > 0:
    level -= 30
print(level)

# Loop 4: a continue that skips the update
n = 0
while n < 8:
    if n % 2 == 0:
        n += 1
        continue
    print(n)
    n += 1
