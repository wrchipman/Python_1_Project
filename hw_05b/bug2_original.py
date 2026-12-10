holder = ""
books = 3

if holder == "":
    print("Error: Holder name cannot be empty.")
if books < 1 or books > 5:
    print("Error: Books must be between 1 and 5.")
print(f"Checked out {books} books for {holder}.")
