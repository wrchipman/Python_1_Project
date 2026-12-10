# task_collector.py
# Collects multiple tasks from the user using a for loop.
# Validates each task name and priority before accepting it.
# Tracks valid and skipped tasks using accumulators.

num_tasks = int(input("How many tasks do you want to enter? "))

tasks_entered = 0    # accumulator: count of valid tasks accepted
tasks_skipped = 0    # accumulator: count of invalid tasks rejected

for i in range(num_tasks):
    print(f"\nTask {i + 1} of {num_tasks}")
    task_name = input("  Task name: ")
    priority = input("  Priority (1, 2, or 3): ")

    # --- Validation ---
    if not task_name:
        print("  Error: Task name cannot be empty.")
        tasks_skipped += 1
        continue
    if priority not in ["1", "2", "3"]:
        print("  Error: Priority must be 1, 2, or 3.")
        tasks_skipped += 1
        continue
    tasks_entered += 1

# --- Summary ---
separator = "-" * 30
print(f"\n{separator}")
print(f"Tasks requested: {num_tasks}")
print(f"Tasks entered: {tasks_entered}")
print(f"Tasks skipped: {tasks_skipped}")
print(separator)
