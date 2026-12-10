# PURE: the result depends only on the two values handed in.
def monthly_fee(months, rate):
    return months * rate


# NOT PURE: it prints. It now gets the number from monthly_fee.
def show_fee(months, rate):
    print("Fee:", monthly_fee(months, rate))


# NOT PURE: it reads from the keyboard, and asking is its whole job.
def ask_months():
    return int(input("Months: "))


# PURE (was NOT PURE because it printed): it only returns the fee.
def fee_with_note(months, rate):
    return monthly_fee(months, rate)


months = ask_months()
fee = fee_with_note(months, 25)
print(f"Your fee is {fee}")
