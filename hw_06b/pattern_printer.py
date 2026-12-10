size = int(input("How big? "))

hash_count = 0
for row in range(1, size + 1):
    for column in range(row):
        print("#", end="")
        hash_count += 1
    print()
print(f"Hashes: {hash_count}")
print()

for row in range(1, size + 1):
    for column in range(1, size + 1):
        print(row * column, end=" ")
    print()
