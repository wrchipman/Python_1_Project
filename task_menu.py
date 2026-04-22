# Loop for chosing an option
def show_menu():
    while True:
        print("-"*40)
        print("MENU")
        print("1. Add a new task")
        print("2. View tasks")
        print("3. Mark Task as Complete")
        print("4. Add task (Quick)")
        print("5. Exit")
        print("-"*40)
        choice = input("Enter your choice: ")
        if choice == "1":
            print("Add a new task")
        elif choice == "2":
            print("View tasks")
        elif choice == "3":
            print("Mark Task as Complete")
        elif choice == "4":
            task_name = get_valid_task_name()
            priority = get_valid_priority()
            print(f"Task: {task_name}")
            print(f"Priority: {priority}")
        elif choice == "5":
            print("Goodbye! Your tasks have been saved.")
            break
        else:
            print("Invalid choice. Please try again.")


def get_valid_task_name():
    """Collect and return a non-empty task name from the user."""
    while True:
        name = input("Task name: ")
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






if __name__ == "__main__":
    show_menu()
