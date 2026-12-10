# task_manager_v3.py
# Multi-task upgrade of task_manager_v2.py: tasks are kept in a list.

def get_valid_task_name():
    """Collect and return a non-empty task name from the user.
       Args: None
       Return: String
    """
    while True:
        name = input("Task name: ").strip()
        if name:
            return name
        print("  Error: Task name cannot be empty. Try again.")

def get_valid_priority():
    """Collect and return a valid priority (1-3) from the user.
       Args: None
       Return: Integer
    """
    while True:
        priority_input = input("Priority (1=high, 2=medium, 3=low): ")
        if priority_input in ["1", "2", "3"]:
            return int(priority_input)
        print("  Error: Priority must be 1, 2, or 3. Try again.")

def get_valid_minutes():
    """Collect and return a valid positive integer of minutes.
       Args: None
       Return: Integer
    """
    while True:
        minutes_input = input("Estimated minutes: ")
        if minutes_input.isdigit() and int(minutes_input) > 0:
            return int(minutes_input)
        print("  Error: Enter a positive whole number. Try again.")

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

def display_task_summary(name, priority, minutes):
    """Display a formatted task summary to the terminal.
       Args: Name: String
             Priority: Integer (1, 2, or 3)
             Minutes: Integer
       Return: None
    """
    label = get_priority_label(priority)
    hours = minutes / 60
    border = "=" * 40
    print(f"\n{border}")
    print(f"Task confirmed: {name}")
    print(f"Priority: {label}")
    print(f"Estimate: {minutes} min ({hours:.1f} hrs)")
    print("Status: pending")
    print(f"{border}")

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
    tasks.append((name, priority, minutes, "pending"))
    return True

def display_all_tasks(tasks):
    """Print every task, grouped by priority: HIGH, then MEDIUM, then LOW."""
    print("--- HIGH ---")
    for number, task in enumerate(tasks, start=1):
        name, priority, minutes, status = task
        if priority == 1:
            print(f"{number}. {name} | {get_priority_label(priority)} | {minutes} min | {status}")
    print("--- MEDIUM ---")
    for number, task in enumerate(tasks, start=1):
        name, priority, minutes, status = task
        if priority == 2:
            print(f"{number}. {name} | {get_priority_label(priority)} | {minutes} min | {status}")
    print("--- LOW ---")
    for number, task in enumerate(tasks, start=1):
        name, priority, minutes, status = task
        if priority == 3:
            print(f"{number}. {name} | {get_priority_label(priority)} | {minutes} min | {status}")

def show_menu(tasks, seen_names):
    """Run the menu loop until the user quits."""
    while True:
        print("-" * 40)
        print("MENU")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Last Task")
        print("4. Task Count")
        print("5. Quit")
        print("-" * 40)
        choice = input("Enter your choice: ")
        if choice == "1":
            if add_task(tasks, seen_names):
                print("Task added.")
            else:
                print("Duplicate task name — not added.")
        elif choice == "2":
            display_all_tasks(tasks)
        elif choice == "3":
            if tasks:
                removed = tasks.pop()
                seen_names.discard(removed[0].lower())
                print(f"Removed: {removed[0]}.")
            else:
                print("No tasks to remove.")
        elif choice == "4":
            total_minutes = 0
            for task in tasks:
                total_minutes += task[2]
            print(f"Total tasks: {len(tasks)}")
            print(f"Total minutes: {total_minutes}")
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
