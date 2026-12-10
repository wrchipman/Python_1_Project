# task_manager_final.py
# Command-line task manager with CSV persistence.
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
from datetime import datetime

TASKS_FILE = os.path.join("data", "tasks.csv")
FIELDNAMES = ["id", "name", "priority", "minutes", "status", "created"]
DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"


def load_tasks():
    """Load tasks from the CSV file.

    Returns:
        A list of task dictionaries, empty if the file can't be read.
    """
    try:
        with open(TASKS_FILE, "r", newline="") as tasks_file:
            reader = csv.DictReader(tasks_file)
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
    """Save the task list to the CSV file, warning if it fails.

    Args:
        tasks: List of task dictionaries.
    """
    try:
        with open(TASKS_FILE, "w", newline="") as tasks_file:
            writer = csv.DictWriter(tasks_file, fieldnames=FIELDNAMES)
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
    """Describe how old a task is.

    Args:
        task: One task dictionary.

    Returns:
        A string such as "Created today".
    """
    age = datetime.now() - task["created"]
    if age.days == 0:
        return "Created today"
    elif age.days == 1:
        return "Created yesterday"
    else:
        return f"Created {age.days} days ago"


def task_stats(tasks):
    """Print task totals and a breakdown by priority.

    Args:
        tasks: List of task dictionaries.
    """
    total_minutes = sum(task["minutes"] for task in tasks)
    print(f"  Total tasks   : {len(tasks)}")
    print(f"  Total minutes : {total_minutes}")
    print(f"  Total hours   : {math.ceil(total_minutes / 60)}")
    for priority in [1, 2, 3]:
        count = 0
        minutes = 0
        for task in tasks:
            if task["priority"] == priority:
                count += 1
                minutes += task["minutes"]
        label = get_priority_label(priority)
        print(f"  {label:<14}: {count} task(s), {minutes} minutes")


def get_valid_index(prompt, max_index):
    """Ask until the user enters a number in range.

    Args:
        prompt: Text shown to the user.
        max_index: Largest number accepted.

    Returns:
        The number typed, from 1 to max_index.
    """
    while True:
        try:
            value = int(input(prompt))
            if 1 <= value <= max_index:
                return value
            print(f"Please enter a number between 1 and {max_index}.")
        except ValueError:
            print("Please enter a valid number.")


def get_valid_task_name(seen_names):
    """Ask for a task name that is not empty or already used.

    Args:
        seen_names: Set of lowercase task names already in use.

    Returns:
        The cleaned task name.
    """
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
    """Ask for a priority until it is 1, 2, or 3.

    Returns:
        The priority as an integer.
    """
    while True:
        priority_input = input("Priority (1=high, 2=medium, 3=low): ")
        if priority_input in ["1", "2", "3"]:
            return int(priority_input)
        print("Error: Priority must be 1, 2, or 3. Try again.")

def get_valid_minutes():
    """Ask for a positive whole number of minutes.

    Returns:
        The minutes as an integer.
    """
    while True:
        minutes_input = input("Estimated minutes: ")
        if minutes_input.isdigit() and int(minutes_input) > 0:
            return int(minutes_input)
        print("Error: Enter a positive whole number. Try again.")

def get_priority_label(priority):
    """Turn a numeric priority into its label.

    Args:
        priority: 1, 2, or 3.

    Returns:
        HIGH, MEDIUM, or LOW.
    """
    if priority == 1:
        return "HIGH"
    elif priority == 2:
        return "MEDIUM"
    else:
        return "LOW"

def get_valid_task(seen_names):
    """Collect all three values for a new task.

    Args:
        seen_names: Set of lowercase task names already in use.

    Returns:
        A tuple of name, priority, and minutes.
    """
    task_name = get_valid_task_name(seen_names)
    priority = get_valid_priority()
    minutes = get_valid_minutes()
    return task_name, priority, minutes


def add_task(tasks, seen_names):
    """Collect a new task, add it to the list, and save.

    Args:
        tasks: List of task dictionaries.
        seen_names: Set of lowercase task names already in use.
    """
    name, priority, minutes = get_valid_task(seen_names)
    seen_names.add(name.lower())
    task = {"name": name, "priority": priority, "minutes": minutes, "status": "pending"}
    task["id"] = random.randint(1000, 9999)
    task["created"] = datetime.now()
    tasks.append(task)
    save_tasks(tasks)
    print("Task added.")


def complete_task(tasks, index):
    """Mark the task at a list index as completed and save.

    Args:
        tasks: List of task dictionaries.
        index: Position in the list, starting at 0.
    """
    if 0 <= index < len(tasks):
        tasks[index]["status"] = "completed"
        save_tasks(tasks)
        print("Task marked as completed.")
    else:
        print("Invalid task index.")


def display_task(task):
    """Print an aligned summary of one task.

    Args:
        task: One task dictionary.
    """
    print(f"  {'ID':<12} {task['id']}")
    print(f"  {'Name':<12} {task['name']}")
    print(f"  {'Priority':<12} {task['priority']}")
    print(f"  {'Minutes':<12} {task['minutes']}")
    print(f"  {'Status':<12} {task['status'].upper()}")
    print(f"  {'Age':<12} {task_age_display(task)}")


def display_all_tasks(tasks):
    """Print every task, grouped by priority.

    Args:
        tasks: List of task dictionaries.
    """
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
    """Show tasks whose names contain the query, ignoring case.

    Args:
        tasks: List of task dictionaries.
        query: Text to look for.
    """
    normalized = query.strip().lower()
    results = [task for task in tasks if normalized in task["name"].lower()]
    if not results:
        print("No matching tasks found.")
    for task in results:
        display_task(task)


def remove_last_task(tasks, seen_names):
    """Remove the most recently added task and save.

    Args:
        tasks: List of task dictionaries.
        seen_names: Set of lowercase task names already in use.
    """
    if tasks:
        removed = tasks.pop()
        seen_names.discard(removed["name"].lower())
        save_tasks(tasks)
        print(f"Removed: {removed['name']}.")
    else:
        print("No tasks to remove.")


def display_total_time(tasks):
    """Print the task count and total estimated minutes.

    Args:
        tasks: List of task dictionaries.
    """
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
    """Run the menu loop until the user quits.

    Args:
        tasks: List of task dictionaries.
        seen_names: Set of lowercase task names already in use.
    """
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
    """Load saved tasks and start the menu."""
    os.makedirs("data", exist_ok=True)
    tasks = load_tasks()
    seen_names = set()
    for task in tasks:
        seen_names.add(task["name"].lower())
    show_menu(tasks, seen_names)


if __name__ == "__main__":
    main()
