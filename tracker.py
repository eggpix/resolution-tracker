"""
Run this file to start tracking your New Year's resolutions!
"""

import time

# 0. START/LOAD A SAVE FILE

# 1. Check in
# 2. Add a new resolution
#    1. Name it
#    2. Add a description
#    3. Set a goal
# 3. Edit/Remove resolutions

def await_input() -> str:
    return input("> ")

def clear_terminal() -> None:
    print("\x1b[2J\x1b[H", end="")

def option_menu(options: list[str]) -> None:
    for index, option in enumerate(options):
        print(f"{index}. {option}")


def load_tracker() -> None:
    pass


def new_tracker() -> None:
    pass


clear_terminal()
print("Welcome to Egg Pixelated's Resolution Tracker!")
option_menu(["Load a tracker", "Create a new tracker"])
select = await_input()
match select:
    case 0:
        pass
    case 1:
        pass
