# while True: a loop that runs until a break ends it.
while True:
    break

# input retry loop: asks again until the answer is valid.
while True:
    answer = input("Type y or n: ")
    if answer in ["y", "n"]:
        break

# sentinel value: an input that means stop.
while True:
    word = input("Word (or stop): ")
    if word == "stop":
        break

# flag variable: a True or False record that something happened.
done = False
while not done:
    done = True
