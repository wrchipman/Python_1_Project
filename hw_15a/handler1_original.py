try:
    with open("menu.txt") as menu_file:
        first_item = menu_file.readline()
except OSError:
    print("The menu can't be opened.")
except FileNotFoundError:
    print("No menu yet. Starting a new one.")
