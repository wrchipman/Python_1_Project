def is_valid_hours(hours):
    return hours >= 1


def take_percent_off(amount, percent):
    return amount - amount * percent / 100


def invoice_fee(hours, rate):
    fee = hours * rate
    if hours > 40:
        fee = take_percent_off(fee, 10)
    if rate > 100:
        fee = take_percent_off(fee, 5)
    return fee


def print_invoice(hours, rate):
    if not is_valid_hours(hours):
        print("Hours must be at least 1.")
        return
    print("Hours:", hours)
    print("Fee:", invoice_fee(hours, rate))


print_invoice(50, 20)
print_invoice(10, 150)
print_invoice(50, 150)
print_invoice(0, 20)
