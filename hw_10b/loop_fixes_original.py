# Program 1: add 10 to every score in the list
scores = [70, 85, 90]
for s in scores:
    s = s + 10
print(scores)

# Program 2: leave only the odd numbers in the list
nums = [2, 4, 5, 6]
for n in nums:
    if n % 2 == 0:
        nums.remove(n)
print(nums)
