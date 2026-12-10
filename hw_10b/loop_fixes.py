# Program 1: add 10 to every score in the list
scores = [70, 85, 90]
# Changing the loop variable does not change the list. Assign by index.
for i in range(len(scores)):
    scores[i] = scores[i] + 10
print(scores)

# Program 2: leave only the odd numbers in the list
nums = [2, 4, 5, 6]
# Removing while walking the list skips items. Walk a copy.
for n in nums.copy():
    if n % 2 == 0:
        nums.remove(n)
print(nums)
