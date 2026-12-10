total = 0

while True:
    entry = input("Number (or done): ")
    if entry == "done":
        break
    total += int(entry)

print(f"Total: {total}")
