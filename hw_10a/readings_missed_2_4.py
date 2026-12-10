temps = [61, 58, 64, 70, 66, 59]

print("First:", temps[0])
print("Last:", temps[-1])
print("Second from end:", temps[-2])
print("Count:", len(temps))
print("70 in temps:", 70 in temps)
print("75 not in temps:", 75 not in temps)

temps[2] = 63
print("After replacement:", temps)

missed = [2, 4]
if missed:
    print(missed[-1])
else:
    print("No readings missed.")
