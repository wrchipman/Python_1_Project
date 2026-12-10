# Program 1: print the times smallest first, and leave times itself alone
times = [42, 35, 51, 28]
ranked = times.sort()
print(ranked)
print(times)

# Program 2: print the roster in alphabetical order, and leave roster alone
def print_sorted(names):
    names.sort()
    print(names)

roster = ["Cleo", "Ana", "Ben"]
print_sorted(roster)
print(roster)
