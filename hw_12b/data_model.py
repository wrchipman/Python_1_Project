records = [
    {"name": "Fern", "water_days": 7, "light": "low", "room": "bath"},
    {"name": "Aloe", "water_days": 14, "light": "high", "room": "kitchen"},
    {"name": "Pothos", "water_days": 10, "light": "medium", "room": "office"},
]

for number, record in enumerate(records, start=1):
    print(f"Record {number}")
    for key, value in record.items():
        print(f"{key}: {value}")
    print()
