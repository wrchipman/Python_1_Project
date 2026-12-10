# Ask user name
name = input("What is your name? ")

# Ask user for task
task_name = input("What is the name of the task? ")
priority = int(input(f"What is the priority of {task_name}? (1, 2, or 3) "))
estimated_time = int(input(f"How many minutes to complete {task_name}? "))

estimated_hours = estimated_time / 60
high_priority = priority == 1
priority_status = ""

if priority == 1:
    priority_status = "High"
elif priority == 2:
    priority_status = "Medium"
elif priority == 3:
    priority_status = "Low"
else:
    priority_status = "Invalid"

if task_name == "":
    print("Warning: No task name provided")
else:
    if high_priority:
        print("***** HIGH PRIORITY -- Act Immediately! *****")
    if estimated_time > 120:
        print("Note: This is a long task — consider breaking it into smaller steps")
    print("-" * 32)
    print(f"Name: {name}")
    print(f"Task Name: {task_name}")
    print(f"Priority: {priority}")
    print(f"Priority Level: {priority_status}")
    print(f"Estimated Time: {estimated_time} min ({round(estimated_hours, 1)} hours)")
    print(f"High Priority: {high_priority}")
    print("-" * 32)
