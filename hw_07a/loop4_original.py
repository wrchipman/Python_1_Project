# Loop 4: should print 1, 3, 5, and 7 and then end
n = 0
while n < 8:
    if n % 2 == 0:
        continue
    print(n)
    n += 1
