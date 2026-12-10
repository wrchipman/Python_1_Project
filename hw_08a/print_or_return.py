def show_double(number):
    print(number * 2)


def get_double(number):
    return number * 2


shown = show_double(6)
got = get_double(6)
print(shown)
print(got)
print(got + 5)

# show_double printed 12 while it ran and shown holds None. get_double printed
# nothing and got holds 12.
# Only get_double can feed a later calculation. shown + 5 would fail because
# None can't be added to a number.
