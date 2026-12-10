# Get the user information
name = input("What is your name? ")
age = int(input("What is your age? "))
height_inches = float(input("What is your height in inches? "))
fav_prog_lang = input("What is your favorite programming language? ")

current_year = 2026
birth_year = current_year - age
height_cm = height_inches * 2.54
profile_complete = True

# Response with the specifics from the user
print(f"Hello, {name}.")
print(f"You are {age} years old.")
print(f"You were born in {birth_year}.")
print(f"Your height is {height_inches} inches, or {height_cm} cm.")
print(f"Your favorite programming language is {fav_prog_lang}.")
print(f"Profile complete: {profile_complete}")
