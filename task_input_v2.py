# task_input_v2.py 
# Upgraded task_input.py -- retries on invalid input instead of exiting
print("=" * 40) 
print(" ADD A NEW TASK") 
print("=" * 40)

# Collect and validate task name 
while True: 
    task_name = input("Task name: ") 
    if task_name: 
        break 
    print(" Error: Task name cannot be empty. Try again.")

# Collect and validate priority 
while True: 
    priority_input = input("Priority (1=high, 2=medium, 3=low): ") 
    if priority_input in ["1", "2", "3"]: 
        priority = int(priority_input) 
        break 
    print(" Error: Priority must be 1, 2, or 3. Try again.")

# Collect and validate estimated minutes 
while True: 
    minutes_input = input("Estimated minutes: ") 
    if minutes_input.isdigit() and int(minutes_input) > 0: 
        minutes = int(minutes_input) 
        break 
    print(" Error: Enter a positive whole number. Try again.")

# Add an Optional Task Description
task_description = input("Enter task description (optional): ")
    
# Add a Due Date to the task
while True:
    due_date = input("Enter the due date (MM/DD): ")
    if due_date and "/" in due_date:
        break

# Determine priority label 
if priority == 1: 
    label = "HIGH" 
elif priority == 2: 
    label = "MEDIUM"
else: 
    label = "LOW"
# Display confirmed task summary 
hours = minutes / 60 
print(f"\n{'=' * 40}") 
print(f"Task confirmed: {task_name}") 
print(f"Priority: {label}") 
print(f"Estimate: {minutes} min ({hours:.1f} hrs)") 
if task_description:
    print(f"Description: {task_description}")
print(f"Due Date: {due_date}")
print(f"Status: pending") 
print(f"{'=' * 40}")
