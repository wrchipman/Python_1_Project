# Ask user name
name = input("What is your name? ")

# Ask user for task
task_name = input("What is the name of the task? ")
priority = int(input("What is the priority of {task_name}? (1, 2, or 3) "))
estimated_time = int(input("How many minutes to complete {task_name}? "))

estimated_hours = estimated_time / 60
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
    if priority == 1:
        print("***** HIGH PRIORITY -- Act Immediately! *****")
    if estimated_time > 120:
        print("Note: This is a long task — consider breaking it into smaller steps")
    print("-"*40)
    print(f"Task: {task_name}")
    print(f"Priority: {priority}")
    print(f"Priority: {priority_status}")
    print(f"Estimated time (minutes): {estimated_time} minutes")
    print(f"Estimated time (hours): {round(estimated_hours, 1)} hours")
    print("-"*40)   
