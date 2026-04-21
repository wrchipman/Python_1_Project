# Ask user for task
valid_task = True
status = "Pending"

task_name = input("What is the name of the task? ")
if not task_name:
    print("Warning: No task name provided")
    valid_task = False
    
priority = int(input("What is the priority of {task_name}? (1, 2, or 3) "))
if priority < 1 or priority > 3:
    print("Warning: Invalid priority")
    valid_task = False

estimated_time = int(input("How many minutes to complete {task_name}? "))
if estimated_time <= 0:
    print("Warning: Invalid estimated time")
    valid_task = False

if valid_task:
    estimated_hours = estimated_time / 60
    priority_level = ""

    if priority == 1:
        priority_level = "High"
        print("***** HIGH PRIORITY -- Act Immediately! *****")
    elif priority == 2:
        priority_level = "Medium"
    elif priority == 3:
        priority_level = "Low"
  
    if estimated_time > 120:
        print("Note: This is a long task — consider breaking it into smaller steps")
    print("-"*40)
    print()
    print(f"Task: {task_name}")
    print(f"Priority: {priority}")
    print(f"Priority: {priority_level}")
    print(f"Estimated time (minutes): {estimated_time} minutes")
    print(f"Estimated time (hours): {round(estimated_hours, 1)} hours")
    print()
    print(f"Status: {status}")
    print()
    print("-"*40)   