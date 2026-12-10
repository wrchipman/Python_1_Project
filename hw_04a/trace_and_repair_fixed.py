laps = 12
lap_length = 400
note = "Distance: "
total = laps * lap_length
total += 250
print(note + str(total))
print("-" * 2)
laps *= 2 + 1
print(laps // 5, laps % 5)
