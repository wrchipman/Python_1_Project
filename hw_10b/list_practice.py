lap_times = [62, 58, 61, 55, 59, 64, 57]

# Prediction: [62, 58, 61]
print(lap_times[:3])
# Prediction: [64, 57]
print(lap_times[-2:])
# Prediction: [62, 61, 59, 57]
print(lap_times[::2])
# Prediction: [57, 64, 59, 55, 61, 58, 62]
print(lap_times[::-1])
# Prediction: [58, 61, 55, 59, 64]
print(lap_times[1:-1])

for lap, seconds in enumerate(lap_times, start=1):
    print(f"Lap {lap}: {seconds} seconds")

total = 0
for seconds in lap_times:
    total += seconds
print("Total:", total)

print("Fastest:", sorted(lap_times)[0])
print(lap_times)
