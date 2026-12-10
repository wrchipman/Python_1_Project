# Part 1: search
pantry = ["flour", "sugar", "eggs", "butter", "salt"]
wanted = input("Search for an ingredient: ")

found = False
for item in pantry:
    if item == wanted:
        found = True
        break

if found:
    print(f"In the pantry: {wanted}")
else:
    print(f"No {wanted} in the pantry.")

# Part 2: a flag that runs the loop
score = 0
running = True
while running:
    score += int(input("Points: "))
    if score >= 10:
        running = False
    print(f"Score: {score}")

print("Game over.")
