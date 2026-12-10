# task_menu.py
# The main menu loop of the CLI Task Manager.
# Placeholder messages stand in for features built in later lessons.

while True:
    print("\n===== Task Manager =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task Complete")
    print("4. Quit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        print("(Add task — coming in a later lesson)")
    elif choice == "2":
        print("(View tasks — coming in a later lesson)")
    elif choice == "3":
        print("(Mark task complete — coming in a later lesson)")
    elif choice == "4":
        print("Goodbye! Your tasks have been saved.")
        break
    else:
        print("Please enter 1, 2, 3, or 4.")
