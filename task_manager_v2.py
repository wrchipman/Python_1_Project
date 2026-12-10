# task_manager_v2.py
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
    print(f"Priority:   	{label}")
    print(f"Estimate:       {minutes} min ({hours:.1f} hrs)")
    print(f"Status:     	pending")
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


# --- Main program ---
# Should be exactly two lines:
# one unpacking call to get_valid_task(), one call to display_task_summary().
if __name__ == "__main__":
    task_name, priority, minutes = get_valid_task()
    display_task_summary(task_name, priority, minutes)
