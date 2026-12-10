# ride_check.py
rider = input("Rider name: ")
height = int(input("Height in inches: "))
has_adult = input("Adult with you? (y/n): ") == "y"

if rider == "":
    label = "NO NAME"
    message = "A name is required."
elif height >= 54:
    label = "FULL"
    message = "You can ride any coaster."
elif height >= 42:
    if has_adult:
        label = "JUNIOR"
        message = "You can ride with an adult."
    else:
        label = "WAIT"
        message = "Find an adult to ride with."
else:
    label = "TOO SHORT"
    message = "Come back when you're taller."

print(f"\nRider: {rider}")
print(f"Pass: {label}")
print(f"Note: {message}")
