# loop: code that repeats.
for n in range(2): print(n)
# iteration: one pass through the body.
for n in range(1): print("one iteration")
# loop variable: the name that holds the current item.
for color in ["red"]: print(color)
# loop body: the part that repeats.
for step in range(2): print("step", step)
# sequence: items in a fixed order.
print(list("abc"))
# iterable: anything a for loop can walk.
for letter in "hi": print(letter)
# off-by-one error: this one means to reach 10 and misses it.
print(list(range(1, 10)))
