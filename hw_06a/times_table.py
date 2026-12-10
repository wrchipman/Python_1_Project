table_number = int(input("Which table? "))
rows = int(input("How many rows? "))

for row in range(1, rows + 1):
    print(f"{table_number} x {row} = {table_number * row}")
