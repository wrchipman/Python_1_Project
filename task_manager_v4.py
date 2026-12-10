# task_manager_v4.py
# Dictionary upgrade to v3.

def get_valid_task_name():
    """Collect and return a non-empty task name from the user.
       Args: None
       Return: String
    """
    while True:
        name = input("Task name: ").strip()
        if name:
            return name
        print("Error: Task name cannot be empty. Try again.")

def get_valid_priority():
    """Collect and return a valid priority (1-3) from the user.
       Args: None
       Return: Integer
    """
    while True:
        priority_input = input("Priority (1=high, 2=medium, 3=low): ")
        if priority_input in ["1", "2", "3"]:
            return int(priority_input)
        print("Error: Priority must be 1, 2, or 3. Try again.")

def get_valid_minutes():
    """Collect and return a valid positive integer of minutes.
       Args: None
       Return: Integer
    """
    while True:
        minutes_input = input("Estimated minutes: ")
        if minutes_input.isdigit() and int(minutes_input) > 0:
            return int(minutes_input)
        print("Error: Enter a positive whole number. Try again.")

def get_priority_label(priority):
    """Return the text label for a given numeric priority.
       Args: Priority: Integer (1, 2, or 3)
       Return: String
    """
    if priority == 1:
        return "HIGH"
    elif priority == 2:
        return "MEDIUM"
    else:
        return "LOW"

def get_valid_task():
    """Call the three collection functions and return all values as a tuple.
       Args: None
       Return: Tuple (Name: String, Priority: Integer, Minutes: Integer)    
    """
    task_name = get_valid_task_name()
    priority  = get_valid_priority()
    minutes   = get_valid_minutes()
    return task_name, priority, minutes


def add_task(tasks, seen_names):
    """
    Collect a validated task and add it to the tasks list.
    Uses seen_names set for O(1) duplicate detection.
    Returns True if the task was added, False if it was a duplicate.
    """
    name, priority, minutes = get_valid_task()
    if name.lower() in seen_names:
        return False
    seen_names.add(name.lower())
    task = {"name": name, "priority": priority, "minutes": minutes, "status": "pending"}
    tasks.append(task)
    return True


def display_task(task):
    """Print a labeled summary of a single task dictionary."""
    for key, value in task.items():
        print(f"  {key}: {value}")


def display_all_tasks(tasks):
    """Print every task, grouped by priority: HIGH, then MEDIUM, then LOW."""
    print("--- HIGH ---")
    for number, task in enumerate(tasks, start=1):
        if task["priority"] == 1:
            print(f"Task: {number}.")
            display_task(task)
    print("--- MEDIUM ---")
    for number, task in enumerate(tasks, start=1):
        if task["priority"] == 2:
            print(f"Task: {number}.")
            display_task(task)
    print("--- LOW ---")
    for number, task in enumerate(tasks, start=1):
        if task["priority"] == 3:
            print(f"Task: {number}.")
            display_task(task)


def remove_last_task(tasks, seen_names):
    """Remove the last task from the tasks list."""
    if tasks:
        removed = tasks.pop()
        seen_names.discard(removed["name"].lower())
        print(f"Removed: {removed['name']}.")
    else:
        print("No tasks to remove.")


def display_total_time(tasks):
    """Print the task count and the total estimated minutes."""
    total_minutes = 0
    for task in tasks:
        total_minutes += task["minutes"]
    print(f"Total tasks: {len(tasks)}")
    print(f"Total minutes: {total_minutes}")


def print_menu():
    """Print the menu options."""
    print("-" * 40)
    print("MENU")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Last Task")
    print("4. Task Count")
    print("5. Quit")
    print("-" * 40)


def show_menu(tasks, seen_names):
    """Run the menu loop until the user quits."""
    while True:
        print_menu()
        choice = input("Enter your choice: ")
        if choice == "1":
            if add_task(tasks, seen_names):
                print("Task added.")
            else:
                print("Duplicate task name — not added.")
        elif choice == "2":
            display_all_tasks(tasks)
        elif choice == "3":
            remove_last_task(tasks, seen_names)
        elif choice == "4":
            display_total_time(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


def main():
    tasks = []
    seen_names = set()
    show_menu(tasks, seen_names)


if __name__ == "__main__":
    main()
