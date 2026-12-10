# task_menu.py
# The main menu loop of the CLI Task Manager.
# Placeholder messages stand in for features built in later lessons.


def show_menu():
    """Print the task manager header and menu options."""
    print("\n===== Task Manager =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task Complete")
    print("4. Quit")
    print("5. Add Task (Quick)")


def get_valid_task_name():
    """Collect and return a non-empty task name from the user."""
    while True:
        name = input("Task name: ").strip()
        if name:
            return name
        print("  Error: Task name cannot be empty. Try again.")


def get_valid_priority():
    """Collect and return a valid priority (1-3) from the user."""
    while True:
        priority_input = input("Priority (1=high, 2=medium, 3=low): ")
        if priority_input in ["1", "2", "3"]:
            return int(priority_input)
        print("  Error: Priority must be 1, 2, or 3. Try again.")


def get_priority_label(priority):
    """Return the text label for a numeric priority."""
    if priority == 1:
        return "HIGH"
    elif priority == 2:
        return "MEDIUM"
    else:
        return "LOW"


if __name__ == "__main__":
    while True:
        show_menu()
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
        elif choice == "5":
            task_name = get_valid_task_name()
            priority = get_valid_priority()
            print(f"Task: {task_name}")
            print(f"Priority: {get_priority_label(priority)}")
        else:
            print("Please enter 1, 2, 3, 4, or 5.")
