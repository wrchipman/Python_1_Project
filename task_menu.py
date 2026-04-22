# Loop for chosing an option
while True:
    print("-"*40)
    print("MENU")
    print("1. Add a new task")
    print("2. View tasks")
    print("3. Mark Task as Complete")
    print("4. Exit")
    print("-"*40)
    choice = input("Enter your choice: ")
    if choice == "1":
        print("Add a new task")
    elif choice == "2":
        print("View tasks")
    elif choice == "3":
        print("Mark Task as Complete")
    elif choice == "4":
        print("Goodbye! Your tasks have been saved.")
        break
    else:
        print("Invalid choice. Please try again.")

