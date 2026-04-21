# Get the user information
name = input("What is your name? ")
age = int(input("what is your age? "))
height = float(input("What is your height in inches? "))

profile_complete = True

approx_birth_year = 2026 - age
height_in_centimeters = height * 2.54


# Response with the specifics from the user 
print(f"Hello {name}. You are {age} years old.")
print(f"You were born in {approx_birth_year}.")
print(f"You are {height_in_centimeters} centimeters tall.") 
print(f"Profile complete: {profile_complete}")