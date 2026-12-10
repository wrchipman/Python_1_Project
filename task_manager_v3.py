# task_manager_v3.py
# Composite function upgrade of task_manager_v1.py.
# get_valid_task() calls the three collection functions
# and returns all values as a tuple for the caller to unpack.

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

def display_task_summary(name, priority, minutes, status):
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
    print(f"Priority:   	{label}")
    print(f"Estimate:       {minutes} min ({hours:.1f} hrs)")
    print(f"Status:     	{status}")
    print(f"{border}")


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
    """Iterates through the current task list
       Args: Tasks: list of current tasks
       Return: None
    """
    for i, task in enumerate(tasks, start=1):
        print(f"Task: {i}.")
        display_task_summary(*task)

def get_valid_task():
    """Call the three collection functions and return all values as a tuple.
       Args: None
       Return: Tuple (Name: String, Priority: Integer, Minutes: Integer)    
    """
    task_name = get_valid_task_name()
    priority  = get_valid_priority()
    minutes   = get_valid_minutes()
    return task_name, priority, minutes

def display_tasks_by_priority(tasks):
    """Displays tasks by priority
       Args: Tasks: list of current tasks
       Return: None
    """
    priorities = {}
    for task in tasks:
        priority = task[1]
        if priority in priorities:
            priorities[priority].append(task)
        else:
            priorities[priority] = [task]
    for priority, tasks in sorted(priorities.items()):
        print(f"Priority: {get_priority_label(priority)}")
        for task in tasks:
            display_task_summary(*task)
        print()

def show_menu(tasks, seen_names):
    while True:
        print("-"*40)
        print("MENU")
        print("1. Add a new task")
        print("2. View tasks")
        print("3. Remove last task")
        print("4. Get task count")
        print("5. Display tasks by priority")
        print("6. Exit")
        print("-"*40)
        choice = input("Enter your choice: ")
        if choice == "1":
            if add_task(tasks, seen_names):
                print("Task added.")
            else:
                print("Duplicate task name. Task not added.")                
        elif choice == "2":
            display_all_tasks(tasks)
        elif choice == "3":
            if tasks:
                tasks.pop()
                print("Last task removed.")
            else:
                print("No tasks to remove.")    
        elif choice == "4":
            total_tasks = len(tasks)
            total_minutes = 0
            for task in tasks:
                total_minutes += task[2]
            print(f"Total tasks: {total_tasks}")
            print(f"Total minutes: {total_minutes}")       
        elif choice == "5":
            display_tasks_by_priority(tasks)    
        elif choice == "6":
            print("Goodbye! Your tasks have been saved.")
            break
        else:
            print("Invalid choice. Please try again.")



def main():
    tasks = []
    seen_names = set()
    show_menu(tasks, seen_names)





if __name__ == "__main__":
    main()

