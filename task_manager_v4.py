# task_manager_v4.py
# Dictionary upgrade to v3.
#
# Saving after every change means closing the terminal loses nothing, at the
# cost of rewriting the whole file each time. Saving only on quit suits large
# files or frequent edits, where losing the latest changes is acceptable.
#
# DATETIME_FORMAT keeps the save and load formats in one place. If the two
# drifted apart, load_tasks() could not read the dates save_tasks() wrote,
# and every one of those rows would be skipped.

import csv
import os
import math
import random
from datetime import datetime, timedelta

TASKS_FILE = os.path.join("data", "tasks.csv")
FIELDNAMES = ["id", "name", "priority", "minutes", "status", "created"]
DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"


def load_tasks():
    """Load tasks from CSV. Returns empty list on any failure."""
    try:
        with open(TASKS_FILE, "r", newline="") as f:
            reader = csv.DictReader(f)
            tasks = []
            for row in reader:
                try:
                    row["priority"] = int(row["priority"])
                    row["minutes"] = int(row["minutes"])
                    created_text = row["created"].split(".")[0]
                    row["created"] = datetime.strptime(created_text, DATETIME_FORMAT)
                except ValueError:
                    continue  # Skip malformed rows silently
                tasks.append(row)
            return tasks
    except FileNotFoundError:
        return []
    except PermissionError:
        print("Warning: Could not read tasks file — permission denied.")
        return []
    except csv.Error:
        print("Warning: Tasks file is malformed — starting with empty list.")
        return []


def save_tasks(tasks):
    """Save the current task list to CSV. Warns on failure, does not crash."""
    try:
        with open(TASKS_FILE, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()
            for task in tasks:
                row = dict(task)
                row["created"] = task["created"].strftime(DATETIME_FORMAT)
                writer.writerow(row)
    except PermissionError:
        print("Warning: Could not save tasks — permission denied.")
    except OSError:
        print("Warning: Could not save tasks — disk error.")


def task_age_display(task):
    """Return a human-readable string describing how old a task is."""
    delta = datetime.now() - task["created"]
    if delta.days == 0:
        return "Created today"
    elif delta.days == 1:
        return "Created yesterday"
    else:
        return f"Created {delta.days} days ago"


def task_stats(tasks):
    """Print total task count, total minutes, and total hours ceiling-rounded."""
    total_minutes = sum(t["minutes"] for t in tasks)
    print(f"  Total tasks   : {len(tasks)}")
    print(f"  Total minutes : {total_minutes}")
    print(f"  Total hours   : {math.ceil(total_minutes / 60)}")


def get_valid_index(prompt, max_index):
    """Collect and return a valid integer index. Retries on bad input."""
    while True:
        try:
            value = int(input(prompt))
            if 1 <= value <= max_index:
                return value
            print(f"Please enter a number between 1 and {max_index}.")
        except ValueError:
            print("Please enter a valid number.")


def get_valid_task_name(seen_names):
    """Collect, normalize, and return a unique non-empty task name."""
    while True:
        raw = input("Enter task name: ")
        name = raw.strip().capitalize()
        if not name:
            print("Error: Task name cannot be empty.")
            continue
        if name.lower() in seen_names:
            print("Duplicate task name — not added.")
            continue
        return name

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

def get_valid_task(seen_names):
    """Collect all three task values and return them as a tuple."""
    task_name = get_valid_task_name(seen_names)
    priority = get_valid_priority()
    minutes = get_valid_minutes()
    return task_name, priority, minutes


def add_task(tasks, seen_names):
    """Collect a validated task and add it to the tasks list."""
    name, priority, minutes = get_valid_task(seen_names)
    seen_names.add(name.lower())
    task = {"name": name, "priority": priority, "minutes": minutes, "status": "pending"}
    task["id"] = random.randint(1000, 9999)
    task["created"] = datetime.now()
    tasks.append(task)
    save_tasks(tasks)
    print("Task added.")


def complete_task(tasks, index):
    """Mark the task at a list index as completed and save."""
    if 0 <= index < len(tasks):
        tasks[index]["status"] = "completed"
        save_tasks(tasks)
        print("Task marked as completed.")
    else:
        print("Invalid task index.")


def display_task(task):
    """Print a formatted aligned summary of a single task dictionary."""
    print(f"  {'ID':<12} {task['id']}")
    print(f"  {'Name':<12} {task['name']}")
    print(f"  {'Priority':<12} {task['priority']}")
    print(f"  {'Minutes':<12} {task['minutes']}")
    print(f"  {'Status':<12} {task['status'].upper()}")
    print(f"  {'Age':<12} {task_age_display(task)}")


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


def search_tasks(tasks, query):
    """Search tasks by name substring. Case-insensitive."""
    normalized = query.strip().lower()
    results = [t for t in tasks if normalized in t["name"].lower()]
    if not results:
        print("No matching tasks found.")
    for task in results:
        display_task(task)


def remove_last_task(tasks, seen_names):
    """Remove the last task from the tasks list."""
    if tasks:
        removed = tasks.pop()
        seen_names.discard(removed["name"].lower())
        save_tasks(tasks)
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
    print("5. Search Tasks")
    print("6. Complete Task")
    print("7. Stats")
    print("8. Random Task")
    print("9. Quit")
    print("-" * 40)


def show_menu(tasks, seen_names):
    """Run the menu loop until the user quits."""
    while True:
        print_menu()
        choice = str(get_valid_index("Enter your choice: ", 9))
        if choice == "1":
            add_task(tasks, seen_names)
        elif choice == "2":
            display_all_tasks(tasks)
        elif choice == "3":
            remove_last_task(tasks, seen_names)
        elif choice == "4":
            display_total_time(tasks)
        elif choice == "5":
            search_tasks(tasks, input("Enter search query: "))
        elif choice == "6":
            if tasks:
                number = get_valid_index("Enter task index to mark as completed: ", len(tasks))
                complete_task(tasks, number - 1)
            else:
                print("No tasks to complete.")
        elif choice == "7":
            task_stats(tasks)
        elif choice == "8":
            if tasks:
                display_task(random.choice(tasks))
            else:
                print("No tasks to select from.")
        elif choice == "9":
            save_tasks(tasks)
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


def main():
    os.makedirs("data", exist_ok=True)
    tasks = load_tasks()
    seen_names = set()
    for task in tasks:
        seen_names.add(task["name"].lower())
    show_menu(tasks, seen_names)


if __name__ == "__main__":
    main()
