# CLI Task Manager

A command-line task manager for keeping track of what you need to do, how important it is, and how long it should take. It is for anyone who is comfortable working in a terminal.

## Features

- Add tasks with a name, priority, and time estimate
- View all tasks grouped by priority
- Search tasks by keyword
- Mark tasks complete or remove the most recent one
- View task statistics, broken down by priority
- Pick a task at random
- CSV persistence, so tasks survive between sessions

## Requirements

- Python 3.10 or later

## Setup

1. Clone the repository and move into it:

   ```
   git clone https://github.com/wrchipman/Python_1_Project.git
   cd Python_1_Project
   ```

2. Create and activate a virtual environment:

   - Mac/Linux: `python3 -m venv venv && source venv/bin/activate`
   - Windows: `python -m venv venv && venv\Scripts\activate`

3. Run the program:

   ```
   python task_manager_final.py
   ```

## Usage

Type the number of a menu option and press Enter.

1. **Add Task:** asks for a name, a priority from 1 (high) to 3 (low), and the estimated minutes. Names that are already in use are refused.
2. **View Tasks:** lists every task grouped by priority, with its number.
3. **Remove Last Task:** removes the task you added most recently.
4. **Task Count:** shows how many tasks you have and their total minutes.
5. **Search Tasks:** shows tasks whose names contain what you type.
6. **Complete Task:** marks a task as completed. Use the number shown in View Tasks.
7. **Stats:** shows the totals, then the count and minutes for each priority.
8. **Random Task:** picks one task for you when you can't decide.
9. **Quit:** saves your tasks and exits.

## Project Background

This is the cumulative project from my Python Foundations course, built up one lesson at a time. It uses functions, loops, lists, sets, dictionaries, CSV files, exception handling, and the standard library.
