# Program 1: print the times smallest first, and leave times itself alone
times = [42, 35, 51, 28]
# sort() changed times and returned None. sorted() builds a new list.
ranked = sorted(times)
print(ranked)
print(times)


# Program 2: print the roster in alphabetical order, and leave roster alone
def print_sorted(names):
    # names is the caller's own list, so sorting it in place changed roster.
    print(sorted(names))


roster = ["Cleo", "Ana", "Ben"]
print_sorted(roster)
print(roster)
