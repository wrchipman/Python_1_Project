from datetime import datetime

SLOT_FORMAT = "%Y-%m-%d %H:%M"

def read_slot(text):
    return datetime.strptime(text, SLOT_FORMAT)

def hours_until(start, now):
    return (start - now).total_seconds() / 3600

def booking_row(booking):
    row = dict(booking)
    row["start"] = booking["start"].strftime(SLOT_FORMAT)
    return row

start = read_slot("2026-12-12 07:30")
now = read_slot("2026-12-11 19:30")
booking = {"class": "Bouldering", "start": start}

print(hours_until(start, now))
file_row = booking_row(booking)
print(booking["start"] - now)
