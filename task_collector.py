# task_collector.py 
# Uses a for loop to collect multiple tasks and display them
num_tasks = int(input("How many tasks do you want to enter? "))

tasks_entered = 0    # accumulator: count of valid tasks accepted
tasks_skipped = 0    # accumulator: count of invalid tasks rejected


# Collect task names using a for loop 
print("\nEnter your tasks:") 
separator = "-" * 30 
print(separator)

# We use range() to drive the input loop 
# Task names are stored in numbered variables for now 
# (In Lesson 10, a list will replace this pattern) 
for task_num in range(1, num_tasks + 1): 
    task_name = input(f"Task {task_num}: ") 
    priority = int(input(f"What is the priority of {task_name}? (1, 2, or 3) "))
    if not task_name: 
        print("Warning: No task name provided")
        tasks_skipped += 1
    elif priority < 1 or priority > 3: 
        print("Warning: Invalid priority")
        tasks_skipped += 1
    else:
        tasks_entered += 1    
    
# Display summary 
print(f"\n{separator}") 
print(f"Tasks Requested: {num_tasks}")
print(f"Tasks entered: {tasks_entered} of {num_tasks}") 
print(f"Tasks skipped: {tasks_skipped}") 
print(separator) 
