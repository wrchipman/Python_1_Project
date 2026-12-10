# 1. "w" mode, three lines
with open("test.txt", "w") as f:
    f.write("first\n")
    f.write("second\n")
    f.write("third\n")
with open("test.txt") as f:
    print(repr(f.read()))

# 2. "w" mode again, writing nothing
with open("test.txt", "w") as f:
    pass
with open("test.txt") as f:
    print(repr(f.read()))

# 3. "a" mode
with open("test.txt", "a") as f:
    f.write("appended\n")
with open("test.txt") as f:
    print(repr(f.read()))

# 4. "r" mode and readlines()
with open("test.txt", "r") as f:
    lines = f.readlines()
for line in lines:
    print(repr(line), repr(line.strip()))
