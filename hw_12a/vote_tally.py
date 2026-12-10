votes = ["tea", "coffee", "tea", "juice", "tea", "coffee"]

tally = {}
for vote in votes:
    tally[vote] = tally.get(vote, 0) + 1

for option, count in tally.items():
    print(f"{option}: {count}")

winner = ""
best = 0
for option, count in tally.items():
    if count > best:
        winner = option
        best = count
print(winner)
