sentence = input("Enter a sentence: ")

total = 0
uppercase = 0
lowercase = 0
spaces = 0
digits = 0

for character in sentence:
    total += 1
    if character.isupper():
        uppercase += 1
    elif character.islower():
        lowercase += 1
    elif character.isspace():
        spaces += 1
    elif character.isdigit():
        digits += 1

print(f"Characters: {total}")
print(f"Uppercase: {uppercase}")
print(f"Lowercase: {lowercase}")
print(f"Spaces: {spaces}")
print(f"Digits: {digits}")
