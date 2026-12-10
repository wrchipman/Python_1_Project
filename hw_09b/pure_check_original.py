def monthly_fee(months, rate):
    return months * rate

def show_fee(months, rate):
    print("Fee:", months * rate)

def ask_months():
    return int(input("Months: "))

def fee_with_note(months, rate):
    fee = months * rate
    print("Fee worked out:", fee)
    return fee
