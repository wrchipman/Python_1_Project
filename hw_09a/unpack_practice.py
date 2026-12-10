def split_distance(meters):
    return meters // 1000, meters % 1000


def safe_pace(minutes, kilometers):
    if kilometers == 0:
        return False, 0.0
    return True, minutes / kilometers


whole_km, extra_meters = split_distance(5300)
print(f"That is {whole_km} km and {extra_meters} m.")

for minutes, kilometers in [(50, 10), (30, 0)]:
    has_pace, pace = safe_pace(minutes, kilometers)
    if has_pace:
        print(f"Pace: {pace} minutes per km")
    else:
        print("No distance, so no pace.")

# Three names: I expect a ValueError, because there are only two values.
#     a, b, c = split_distance(5300)
# One name: I expect the tuple (5, 300).
result = split_distance(5300)
print(result)
# Wrong order: I expect no error, with the numbers swapped.
extra_meters, whole_km = split_distance(5300)
print(whole_km, extra_meters)
