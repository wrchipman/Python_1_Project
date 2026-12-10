from datetime import datetime

RENTAL_FORMAT = "%Y-%m-%d %H:%M"


def rental_status(due_text, now_text):
    due = datetime.strptime(due_text, RENTAL_FORMAT)
    now = datetime.strptime(now_text, RENTAL_FORMAT)
    if now < due:
        return "Not due yet"
    days = (now - due).days
    if days == 0:
        return "Overdue today"
    if days == 1:
        return "Overdue since yesterday"
    return f"Overdue by {days} days"


print(rental_status("2026-12-01 09:00", "2026-12-01 08:00"))
print(rental_status("2026-12-01 09:00", "2026-12-01 15:00"))
print(rental_status("2026-12-01 09:00", "2026-12-02 12:00"))
print(rental_status("2026-12-01 09:00", "2026-12-06 10:00"))
