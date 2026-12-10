# task_input.py
# Collects and validates a single task from the user.
# Uses guard clauses to reject invalid input before processing.

task_name = input("Enter task name: ")
priority = int(input("Enter priority (1, 2, or 3): "))
minutes = int(input("Enter estimated minutes: "))

# --- Validation (guard clauses) ---
if not task_name:
    print("Error: Task name cannot be empty.")
elif priority < 1 or priority > 3:
    print("Error: Priority must be 1, 2, or 3.")
elif minutes <= 0:
    print("Error: Time estimate must be greater than zero.")
else:
    # --- Display (only reached if all inputs are valid) ---
    if priority == 1:
        label = "HIGH"
    elif priority == 2:
        label = "MEDIUM"
    else:
        label = "LOW"

    print("-" * 40)
    print(f"Task: {task_name}")
    print(f"Priority: {label}")
    print(f"Estimated minutes: {minutes}")
    print(f"Estimated hours: {round(minutes / 60, 1)}")
    print("Status: pending")
    print("-" * 40)
