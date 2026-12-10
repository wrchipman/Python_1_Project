minutes_late = 45

if minutes_late >= 10:
    late_fee = 2
elif minutes_late >= 30:
    late_fee = 6
else:
    late_fee = 0
print(late_fee)
